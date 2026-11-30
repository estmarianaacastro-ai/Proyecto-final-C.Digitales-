<div align="center">

# 📡 Radar WiFi de largo alcance

### Escáner de redes 2.4 GHz con dos Raspberry Pi Pico 2W enlazadas por radio nRF24L01+PA+LNA

**Mira en un radar web las redes WiFi que te rodean, incluso las que solo ve un nodo remoto.**

![Raspberry Pi Pico 2W](https://img.shields.io/badge/Raspberry%20Pi-Pico%202W-c51a4a)
![nRF24L01+](https://img.shields.io/badge/Radio-nRF24L01%2B%20PA%2BLNA-blue)
![MicroPython](https://img.shields.io/badge/Firmware-MicroPython-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

<img src="media/interfaz_principal.jpeg" alt="Radar WiFi en el celular" width="320">

</div>

---

## 🌌 El problema

La banda de 2.4 GHz está llena de routers, cámaras, impresoras y dispositivos IoT. Las apps del celular muestran una lista de redes, pero solo las que están al alcance del celular y sin una idea clara del entorno. Los equipos profesionales son caros y poco portátiles.

## 💡 La solución

Este proyecto es un **escáner WiFi de dos nodos**:

- **Nodo remoto (Raspberry 2):** escanea redes con el chip WiFi del Pico 2W y envía cada una por radio.
- **Nodo receptor (Raspberry 1):** escanea sus propias redes, recibe los datos del nodo remoto, los combina y **sirve una página web con un radar** a la que te conectas desde el celular.

El enlace entre los dos nodos usa módulos **nRF24L01+ con PA+LNA y antena externa**, pensados para llegar más lejos que el WiFi del propio Pico. Así el radar muestra redes que el receptor, por sí solo, no alcanzaría a ver.

```
 NODO REMOTO (Raspberry 2)                     NODO RECEPTOR (Raspberry 1)
 ┌──────────────────────┐                      ┌──────────────────────┐
 │ Pico 2W: escanea WiFi│                      │ Pico 2W: escanea WiFi│
 │ nRF24L01+PA+LNA      │ ── 2.4 GHz, canal 40 ─► nRF24L01+PA+LNA     │
 └──────────────────────┘                      │ Punto de acceso +    │
                                               │ servidor web (radar) │
                                               └──────────┬───────────┘
                                                          │ WiFi "Scanner-Pico"
                                                          ▼
                                                   Celular / PC
```

## ✨ Características

- 🎯 **Radar web** con un punto por red; el color indica el tipo de seguridad
- 🔗 **Dos fuentes combinadas:** redes locales, redes remotas y redes vistas por ambos nodos (columna *Origen*)
- 📶 Datos por red: SSID, BSSID, canal, RSSI, RSSI máximo, seguridad, detecciones y última vez vista
- 🎚️ **Filtro de potencia visible** (−100 a −20 dBm) y filtro por texto
- 📈 **Gráfica de potencia recibida vs. tiempo** por red
- 📋 **Lista ordenable** y exportación a **CSV**
- ⏸️ Botones de **Pausar** y **Limpiar**
- 🔋 Portátil: alimentación por USB o batería Li-ion 18650
- 🌐 Sin instalar nada: el Pico crea su propia red WiFi y sirve la página

En una prueba con el celular conectado a `192.168.4.1`, el radar mostró **58 redes visibles**.

## 🖥️ Interfaz web

| Radar | Datos y gráficas | Lista de dispositivos |
|---|---|---|
| <img src="media/interfaz_principal.jpeg" width="220"> | <img src="media/datos_y_graficas.jpeg" width="220"> | <img src="media/lista_dispositivos.jpeg" width="220"> |

**Cómo leer el radar**

- **Distancia al centro:** intensidad de señal (RSSI). Cerca del centro, señal más fuerte.
- **Ángulo:** canal WiFi (CH1 arriba, en sentido horario). **No es la dirección física** de la red.
- **Zonas:** las redes que ve mejor el nodo receptor ocupan la zona interior; las que llegan más fuertes por el nodo remoto, la exterior.
- **Posición esquemática:** el radar no mide distancia real, la estima de forma relativa a partir del RSSI.

🎥 **Video de demostración:** https://drive.google.com/file/d/1-SUUIGqqKANA4wT0SkIdOqczXK_GrLFh/view?usp=sharing

## 🧠 ¿Cómo funciona?

1. La Raspberry 2 ejecuta `wifi.scan()` cada 3 s y envía por nRF24 un paquete de 9 bytes por cada red:

| Byte | Contenido |
|---|---|
| 0 | Marca `D` |
| 1-6 | BSSID |
| 7 | RSSI en dBm (byte con signo) |
| 8 | Canal WiFi |

2. La Raspberry 1 escanea cada 2 s, aplica un filtro exponencial al RSSI y guarda las redes por BSSID.
3. Recibe los paquetes nRF24 y los guarda como redes remotas.
4. Su servidor HTTP responde en `/api` con un JSON (redes locales y remotas); la página lo consulta cada 1 s.
5. El navegador une ambas listas por BSSID y dibuja el radar.

Radio: canal 40 (2440 MHz), SPI0 a 4 MHz, confirmación automática y CRC activados.

## 🔌 Conexión del nRF24L01+ (igual en ambos nodos)

| nRF24L01+ | Pico 2W |
|---|---|
| VCC | 3V3 (con condensador de 10-100 µF + 100 nF cerca del módulo) |
| GND | GND |
| CE | GP20 |
| CSN | GP17 |
| SCK | GP18 |
| MOSI | GP19 |
| MISO | GP16 |

> ⚠️ Los módulos PA+LNA son sensibles al ruido de alimentación: sin el condensador de desacople pueden fallar. Alimentar siempre a 3.3 V y con la antena conectada.

## 🧰 Materiales

| Cant. | Componente |
|---|---|
| 2 | Raspberry Pi Pico 2W |
| 2 | Módulo nRF24L01+ PA+LNA con conector SMA |
| 2 | Antena 2.4 GHz SMA |
| 2 | Condensador 10-100 µF y 100 nF |
| 1-2 | Batería Li-ion 18650 de 1200 mAh, 3.7 V |
| — | [Cables, módulo de carga/elevador, carcasa] |

## 🚀 Inicio rápido

1. Clona el repositorio:
   ```bash
   git clone https://github.com/estmarianaacastro-ai/Proyecto-final-C.Digitales.git
   ```
2. Instala MicroPython en las dos Pico 2W y arma el cableado de la tabla anterior.
3. **Raspberry 2 (remoto):** copia `firmware/transmisor/maintransmisor.py` como `main.py` y `firmware/nrf24.py`.
4. **Raspberry 1 (receptor):** copia `firmware/receptor/mainReceptor.py` como `main.py`, `firmware/nrf24.py` y `web/index.html`.
5. Cambia `AP_PASS` en el receptor por una contraseña propia.
6. Enciende las dos Pico. En tu celular conéctate a la red `Scanner-Pico` y abre `http://192.168.4.1`.

## 📂 Estructura del repositorio

```
├── firmware/
│   ├── transmisor/maintransmisor.py   # Nodo remoto: escaneo + envío por nRF24
│   ├── receptor/mainReceptor.py       # Nodo receptor: AP + recepción + servidor web
│   └── nrf24.py                       # Driver del nRF24L01+
├── web/index.html                     # Radar (se sirve desde el Pico)
├── hardware/                          # Esquemáticos y PCB (KiCad), lista de materiales
├── mediciones/                        # Capturas con sus archivos fuente
├── docs/                              # Informe técnico y exportación del radar (PDF)
└── media/                             # Fotos, capturas y video
```

## 📏 Resultados

| Medida | Valor |
|---|---|
| Redes visibles en la prueba con el celular | 58 |
| Intervalo de escaneo (receptor / transmisor) | 2 s / 3 s |
| Actualización de la interfaz | 1 s |
| Alcance del enlace nRF24 en línea de vista | [X] m |
| Entrega de paquetes a [X] m | [X] % |
| Autonomía con batería 18650 | [X] h |

## ⚠️ Limitaciones conocidas

- El nRF24L01+ **no decodifica tramas WiFi**: se usa como enlace de datos. La identificación de redes la hace el chip WiFi (CYW43439) de cada Pico.
- Las redes vistas solo por el nodo remoto **no muestran SSID**, porque el paquete no lo incluye.
- El radar muestra **cercanía relativa** por RSSI, no distancia ni dirección reales.
- La medición de espectro con el nRF24 está **pausada** en esta versión para priorizar la recepción.
- Los campos *Oculta* y *Seguridad* se están revisando: en la exportación aparecen casi siempre iguales.

## 🗺️ Trabajo futuro

- [ ] Incluir el SSID en el paquete nRF24 (por ejemplo, en un segundo paquete)
- [ ] Reactivar el anillo de espectro del radar
- [ ] Corregir la lectura de seguridad y redes ocultas
- [ ] Antena direccional para estimar dirección
- [ ] PCB propia y carcasa impresa en 3D

## 📚 Documentación

- [Informe técnico completo](./docs)
- [Exportación del radar (PDF)](./docs)
- [Mediciones y archivos fuente](./mediciones)

## 👥 Equipo

| Integrante | Rol |
|---|---|
| Luis Lemus | [Hardware y electrónica] |
| Stefany Caceres | [Firmware e interfaz web] |
| Mariana Castro | [Mediciones y validación] |


## 🙏 Agradecimientos

Queremos agradecer de manera especial al profesor **José Rugeles**, quien
nos guio durante todo el proyecto con sus explicaciones, sus
recomendaciones técnicas y su exigencia, que nos llevó a probar, medir y
documentar cada parte del trabajo.

