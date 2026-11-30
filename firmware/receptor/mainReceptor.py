# Escaner WiFi + receptor nRF24 - Raspberry Pi Pico 2 W
# Archivos en la Pico: main.py, nrf24.py e index.html
#
# Cableado nRF24L01:
# SCK -> GP18
# MOSI -> GP19
# MISO -> GP16
# CSN -> GP17
# CE  -> GP20
# GND -> GND
#
# Esta versión pausa la medición de espectro del nRF24
# para recibir los datos enviados por la Raspberry 2.

import network
import time
import json
import os
import uasyncio as asyncio

from machine import Pin, SPI
from nrf24 import NRF24


# ------------------------------------------------------------
# Configuración
# ------------------------------------------------------------

AP_SSID = "Scanner-Pico"
AP_PASS = "scanner1234"

SCAN_EVERY_S = 2
MAX_DEVICES = 150

# Opcional: conectar también a un router.
# Dejar vacío para desactivar.
HOME_SSID = ""
HOME_PASS = ""


# ------------------------------------------------------------
# Estado
# ------------------------------------------------------------

# Redes detectadas por el escáner Wi-Fi de Raspberry 1
devices = {}

# Paquetes recibidos desde Raspberry 2
remote_devices = {}

# Se conserva en la API, pero la medición de espectro queda pausada.
spectrum = [0] * 81

nrf = None


def uptime():
    return time.ticks_ms() // 1000


def sec_text(s):
    if s == 0:
        return "Abierta"

    p = []
    if s & 1:
        p.append("WEP")
    if s & 2:
        p.append("WPA")
    if s & 4:
        p.append("WPA2")
    if s & 8:
        p.append("WPA3")

    return "/".join(p) if p else str(s)


# ------------------------------------------------------------
# Inicialización del nRF24L01
# ------------------------------------------------------------

def create_radio():
    spi = SPI(
        0,
        baudrate=4_000_000,
        polarity=0,
        phase=0,
        sck=Pin(18),
        mosi=Pin(19),
        miso=Pin(16)
    )

    radio = NRF24(
        spi,
        csn=17,
        ce=20,
        channel=40,
        power=3,
        rate=1,
        auto_ack=True,
        crc=True
    )

    return radio


# ------------------------------------------------------------
# Escaneo Wi-Fi local de Raspberry 1
# ------------------------------------------------------------

async def wifi_task(sta):
    while True:
        try:
            # Este escaneo puede bloquear brevemente la ejecución.
            res = sta.scan()

        except Exception as e:
            print("scan error:", e)
            res = []

        now = uptime()

        for ssid, bssid, ch, rssi, sec, hidden in res:
            mac = ":".join("%02x" % b for b in bssid)
            name = ssid.decode("utf-8", "ignore")

            d = devices.get(mac)

            if d is None:
                if len(devices) >= MAX_DEVICES:
                    continue

                devices[mac] = {
                    "ssid": name,
                    "bssid": mac,
                    "ch": ch,
                    "rssi": rssi,
                    "rssi_filtered": rssi,
                    "rssi_max": rssi,
                    "sec": sec_text(sec),
                    "hidden": int(hidden),
                    "first": now,
                    "last": now,
                    "n": 1
                }

            else:
                d["ssid"] = name or d["ssid"]
                d["ch"] = ch
                d["rssi"] = rssi

                # Filtro exponencial para reducir fluctuaciones.
                prev = d.get("rssi_filtered", rssi)
                d["rssi_filtered"] = int(
                    round(0.55 * rssi + 0.45 * prev)
                )

                if rssi > d["rssi_max"]:
                    d["rssi_max"] = rssi

                d["last"] = now
                d["n"] += 1

        await asyncio.sleep(SCAN_EVERY_S)


# ------------------------------------------------------------
# Recepción de paquetes de Raspberry 2 por nRF24
# ------------------------------------------------------------

async def nrf_receive_task():
    if nrf is None:
        print("nRF24 no disponible; no se inicia la recepción")
        return

    nrf.start_listening()
    print("nRF24 escuchando a Raspberry 2...")

    while True:
        try:
            while nrf.any():
                paquete = nrf.recv()

                # Formato enviado por Raspberry 2:
                # byte 0: "D"
                # bytes 1-6: BSSID
                # byte 7: RSSI con signo
                # byte 8: canal Wi-Fi

                if len(paquete) >= 9 and paquete[0] == ord("D"):
                    bssid_bytes = paquete[1:7]

                    bssid = ":".join(
                        "%02x" % b for b in bssid_bytes
                    )

                    # Convertir RSSI de byte sin signo a valor con signo.
                    rssi = paquete[7]
                    if rssi >= 128:
                        rssi -= 256

                    canal = paquete[8]
                    now = uptime()

                    d = remote_devices.get(bssid)

                    if d is None:
                        remote_devices[bssid] = {
                            "bssid": bssid,
                            "rssi": rssi,
                            "ch": canal,
                            "first": now,
                            "last": now,
                            "n": 1
                        }
                    else:
                        d["rssi"] = rssi
                        d["ch"] = canal
                        d["last"] = now
                        d["n"] += 1

                    print(
                        "Recibido:", bssid,
                        "| RSSI:", rssi,
                        "| Canal Wi-Fi:", canal
                    )

        except Exception as e:
            print("Error recibiendo nRF24:", e)

        await asyncio.sleep_ms(5)


# ------------------------------------------------------------
# Servidor web
# ------------------------------------------------------------

async def send(w, status, ctype, body):
    if isinstance(body, str):
        body = body.encode()

    w.write(
        (
            "HTTP/1.1 %s\r\n"
            "Content-Type: %s\r\n"
            "Content-Length: %d\r\n"
            "Cache-Control: no-store\r\n"
            "Connection: close\r\n\r\n"
        ) % (status, ctype, len(body))
    )

    w.write(body)
    await w.drain()


async def send_file(w, path, ctype):
    try:
        size = os.stat(path)[6]

    except OSError:
        await send(
            w,
            "404 Not Found",
            "text/plain",
            "Falta " + path + " en la Pico. Sube index.html junto a main.py."
        )
        return

    w.write(
        (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: %s\r\n"
            "Content-Length: %d\r\n"
            "Connection: close\r\n\r\n"
        ) % (ctype, size)
    )

    with open(path, "rb") as f:
        while True:
            chunk = f.read(1024)

            if not chunk:
                break

            w.write(chunk)
            await w.drain()


async def handle(r, w):
    try:
        line = await r.readline()

        while True:
            h = await r.readline()

            if h in (b"\r\n", b"\n", b""):
                break

        parts = line.decode().split(" ")
        path = parts[1].split("?")[0] if len(parts) > 1 else "/"

        if path == "/api":
            out = json.dumps({
                "up": uptime(),
                "nrf": nrf is not None,
                "spectrum": spectrum,
                "devices": list(devices.values()),
                "remote_devices": list(remote_devices.values())
            })

            await send(w, "200 OK", "application/json", out)

        elif path == "/clear":
            devices.clear()
            remote_devices.clear()

            await send(w, "200 OK", "text/plain", "ok")

        elif path in ("/", "/index.html"):
            await send_file(
                w,
                "index.html",
                "text/html; charset=utf-8"
            )

        else:
            await send(w, "404 Not Found", "text/plain", "404")

    except Exception as e:
        print("http error:", e)

    finally:
        try:
            w.close()
            await w.wait_closed()
        except Exception:
            pass


# ------------------------------------------------------------
# Programa principal
# ------------------------------------------------------------

async def main():
    global nrf

    # Inicializar radio
    try:
        nrf = create_radio()
        print("nRF24 inicializado para recepción")

    except Exception as e:
        nrf = None
        print("Error nRF24:", e)

    # Crear punto de acceso
    ap = network.WLAN(network.AP_IF)
    ap.config(essid=AP_SSID, password=AP_PASS)
    ap.active(True)

    # Activar interfaz Wi-Fi para escaneo
    sta = network.WLAN(network.STA_IF)
    sta.active(True)

    while not ap.active():
        await asyncio.sleep_ms(100)

    print(
        "AP listo: %s -> http://%s"
        % (AP_SSID, ap.ifconfig()[0])
    )

    # Conexión opcional al router
    if HOME_SSID:
        sta.connect(HOME_SSID, HOME_PASS)

        for _ in range(30):
            if sta.isconnected():
                break

            await asyncio.sleep(1)

        if sta.isconnected():
            print(
                "Red local -> http://%s"
                % sta.ifconfig()[0]
            )
        else:
            print("No se pudo unir a", HOME_SSID)

    # Iniciar servidor web
    await asyncio.start_server(handle, "0.0.0.0", 80)

    # Iniciar tareas
    asyncio.create_task(wifi_task(sta))
    asyncio.create_task(nrf_receive_task())

    # Mantener el programa activo
    while True:
        await asyncio.sleep(60)


asyncio.run(main())