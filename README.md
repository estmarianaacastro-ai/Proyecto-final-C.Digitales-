# Raspberry 2 (nodo remoto): escanea redes Wi-Fi y las envía por nRF24L01+
#
# Cableado nRF24L01 (igual que el receptor):
# SCK -> GP18, MOSI -> GP19, MISO -> GP16, CSN -> GP17, CE -> GP20
#
# Paquetes enviados:
#   "D" (9 bytes):  D + BSSID(6) + RSSI(1, con signo) + canal(1)
#   "S" (32 bytes): S + BSSID(6) + SSID(hasta 25 bytes, relleno con 0)
#                   (opcional, ver ENVIAR_SSID)

import network
import time
from machine import Pin, SPI
from nrf24 import NRF24

# ------------------------------------------------------------
# Configuración
# ------------------------------------------------------------
CANAL_RADIO = 40          # Debe ser igual en el receptor
SCAN_CADA_S = 3           # Segundos entre escaneos
PAUSA_MS = 30             # Pausa entre paquetes
REINTENTOS = 3            # Reintentos por paquete si no hay confirmación
ENVIAR_SSID = True        # Envía un segundo paquete con el nombre de la red

led = Pin("LED", Pin.OUT)

# ------------------------------------------------------------
# Hardware
# ------------------------------------------------------------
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
    channel=CANAL_RADIO,
    power=3,
    rate=1,
    auto_ack=True,
    crc=True
)

wifi = network.WLAN(network.STA_IF)
wifi.active(True)


# ------------------------------------------------------------
# Funciones
# ------------------------------------------------------------
def mac_texto(b):
    return ":".join("%02x" % x for x in b)


def enviar(paquete):
    """Envía un paquete con reintentos. Devuelve True si hubo confirmación."""
    for i in range(REINTENTOS):
        try:
            if radio.send(paquete):
                return True
        except Exception as e:
            print("Error nRF24:", e)
        time.sleep_ms(20 * (i + 1))
    return False


def paquete_datos(bssid, rssi, canal):
    return bytes([ord("D")]) + bytes(bssid) + bytes([rssi & 0xFF, canal & 0xFF])


def paquete_ssid(bssid, ssid):
    p = bytes([ord("S")]) + bytes(bssid) + bytes(ssid[:25])
    return p + bytes(32 - len(p))          # relleno con ceros hasta 32 bytes


# ------------------------------------------------------------
# Programa principal
# ------------------------------------------------------------
print("Raspberry 2: escaneando redes Wi-Fi...")

while True:
    inicio = time.ticks_ms()

    try:
        redes = wifi.scan()
        # Las más fuertes primero: si el ciclo se corta, no se pierden las mejores
        redes.sort(key=lambda r: r[3], reverse=True)

        enviados = 0
        fallidos = 0

        for ssid, bssid, canal, rssi, seguridad, oculto in redes:
            if enviar(paquete_datos(bssid, rssi, canal)):
                enviados += 1
                led.toggle()
                print("Enviado:", mac_texto(bssid), "| RSSI:", rssi, "| Canal:", canal)
            else:
                fallidos += 1
                print("Sin confirmación:", mac_texto(bssid))

            if ENVIAR_SSID and ssid:
                enviar(paquete_ssid(bssid, ssid))

            time.sleep_ms(PAUSA_MS)

        print(
            "Escaneo listo: %d redes, %d enviadas, %d sin confirmar"
            % (len(redes), enviados, fallidos)
        )

    except Exception as e:
        print("Error en Raspberry 2:", e)

    # Mantiene el periodo total constante, sin contar lo que tardó el escaneo
    gastado = time.ticks_diff(time.ticks_ms(), inicio) // 1000
    time.sleep(max(1, SCAN_CADA_S - gastado))
