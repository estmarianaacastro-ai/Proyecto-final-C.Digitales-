import network
import time
from machine import Pin, SPI
from nrf24 import NRF24

# nRF24L01: SPI0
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

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

print("Raspberry 2: escaneando redes Wi-Fi...")

while True:
    try:
        redes = wifi.scan()
        enviados = 0

        for ssid, bssid, canal, rssi, seguridad, oculto in redes:
            # Registro de 9 bytes:
            # D + BSSID(6) + RSSI(1) + canal Wi-Fi(1)
            paquete = bytes([
                ord("D"),
                bssid[0], bssid[1], bssid[2],
                bssid[3], bssid[4], bssid[5],
                rssi & 0xFF,
                canal
            ])

            ok = radio.send(paquete)

            if ok:
                enviados += 1
                print(
                    "Enviado:",
                    ":".join("%02x" % b for b in bssid),
                    "| RSSI:", rssi,
                    "| Canal Wi-Fi:", canal
                )
            else:
                print(
                    "Falló envío:",
                    ":".join("%02x" % b for b in bssid)
                )

            # Pausa breve entre paquetes
            time.sleep_ms(30)

        print("Escaneo terminado. Paquetes enviados:", enviados)

    except Exception as e:
        print("Error en Raspberry 2:", e)

    time.sleep(3)