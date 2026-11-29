<div align="center">

# 📡 SpectraPico

### Radar de dispositivos 2.4 GHz de largo alcance

**Ve lo invisible: detecta y visualiza en un radar los dispositivos inalámbricos a tu alrededor.**

![Raspberry Pi Pico 2W](https://img.shields.io/badge/Raspberry%20Pi-Pico%202W-c51a4a)
![nRF24L01+](https://img.shields.io/badge/Radio-nRF24L01%2B%20PA%2BLNA-blue)
![MicroPython](https://img.shields.io/badge/Firmware-MicroPython-green)
![KiCad](https://img.shields.io/badge/Hardware-KiCad-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

[GIF PRINCIPAL: EL RADAR DE LA INTERFAZ WEB EN ACCIÓN]

</div>

---

## 🌌 El problema: un entorno inalámbrico invisible

Cada vez que abres una página web, usas un mando o enciendes un dron,
compartes la **banda ISM de 2.4 GHz** con cientos de dispositivos: routers
WiFi, Bluetooth, cámaras, sensores IoT, teclados inalámbricos y hasta
hornos microondas. Son apenas 83.5 MHz para todos, y casi nadie puede ver
**qué hay realmente a su alrededor**.

Los analizadores profesionales cuestan cientos o miles de dólares, y las
apps de celular solo muestran listas de redes WiFi, sin una imagen clara
del entorno.

## 💡 La solución

**SpectraPico** es un escáner portátil, económico y de código abierto que
convierte ese entorno invisible en un **radar interactivo**. Detecta
dispositivos y redes en 2.4 GHz y los muestra como puntos en una pantalla
de radar, con toda su información al alcance de un toque.

| Componente | Qué aporta |
|---|---|
| **nRF24L01+ con PA+LNA y antena externa** | Detección de actividad en los canales de 2.4 GHz con mayor sensibilidad y alcance gracias al amplificador de bajo ruido |
| **Raspberry Pi Pico 2W (RP2350 + CYW43439)** | Procesamiento, escaneo de redes WiFi y servidor web con el radar |

[DIAGRAMA DE BLOQUES]

## ✨ Características

- 🎯 **Interfaz web tipo radar** que muestra en tiempo real los
  dispositivos encontrados
- 📋 **Datos de cada dispositivo** al seleccionarlo: [SSID, BSSID, canal,
  RSSI, seguridad, última detección]
- 📶 **Detección de redes WiFi** gracias al chip CYW43439 del Pico 2W
- 🔭 **Barrido de 126 canales** (2400 a 2525 MHz) para detectar actividad
- 📏 **Largo alcance** validado en campo: **[X] m** en línea de vista
- 🌐 **Sin instalar nada**: el dispositivo sirve la página y se consulta
  desde cualquier celular o computador
- 🔋 **Portátil**: USB o batería, autonomía de [X] h
- 🔓 **Abierto**: esquemáticos, firmware, mediciones y documentación
  disponibles para replicar el proyecto

## 🧠 ¿Cómo funciona?

1. El nRF24L01+ sintoniza cada uno de sus 126 canales de 1 MHz y lee su
   **detector de potencia (`RPD`)**, que indica si hay energía por encima
   de aproximadamente −64 dBm.
2. El chip **CYW43439** del Pico 2W escanea las redes WiFi y obtiene SSID,
   BSSID, canal y RSSI.
3. El firmware combina ambos resultados y genera la lista de dispositivos
   detectados.
4. El servidor web publica los datos y la página los dibuja en el radar.

[DIAGRAMA DEL FLUJO DE DATOS]

## 🖥️ Interfaz web: el radar

El Pico 2W levanta su propio punto de acceso [o se conecta a tu red] y
sirve una página con un radar de barrido animado:

- **Puntos en el radar:** cada dispositivo o red detectada aparece como un
  punto.
- **Distancia al centro:** [representa la intensidad de señal (RSSI): más
  cerca del centro, señal más fuerte].
- **Posición angular:** [se asigna según el canal / orden de detección].
  *El sistema no mide la dirección real de llegada de la señal.*
- **Detalles:** al tocar un punto se despliega la información completa del
  dispositivo.
- **Actualización en vivo** cada [X] segundos.

[CAPTURA DEL RADAR]

[CAPTURA DE LA FICHA DE UN DISPOSITIVO]

## 🎯 ¿Para quién es?

- 🛠️ **Técnicos de redes**: ver rápidamente qué redes y dispositivos hay
  en una zona
- 🎓 **Estudiantes y makers**: aprender RF, SPI, servidores web embebidos
  y visualización de datos
- 🏠 **Usuarios domésticos**: entender qué rodea su red WiFi
- 🚁 **Aficionados a drones y radiocontrol**: revisar el entorno
  inalámbrico antes de operar

## ⚠️ Alcance y limitaciones

- ✅ Detecta actividad en 2.4 GHz y redes WiFi cercanas
- ✅ Muestra los dispositivos encontrados en un radar con sus datos
- ✅ Alcance ampliado gracias al PA+LNA y a la antena externa
- ❌ El nRF24 no decodifica tramas 802.11; la identificación de redes
  proviene del chip WiFi del Pico 2W
- ❌ El `RPD` es una medición binaria con umbral fijo, no una potencia
  absoluta en dBm
- ❌ El radar **no determina la dirección** de los dispositivos, ya que no
  se usa una antena direccional

## 🧰 Hardware

| Cant. | Componente |
|---|---|
| 1 | Raspberry Pi Pico 2W |
| 1 | Módulo nRF24L01+ PA+LNA con conector SMA |
| 1 | Antena 2.4 GHz SMA |
| 1 | Condensador 10-100 µF + 100 nF (desacople) |
| 1 | [Pantalla / carcasa / batería] |

Esquemáticos y PCB en [`/hardware`](./hardware).

## 🚀 Inicio rápido

1. Clona el repositorio:
   ```bash
   git clone https://github.com/[usuario]/[repositorio].git
   ```
2. Arma el circuito según [`/hardware/esquematico.pdf`](./hardware).
3. Instala MicroPython en el Pico 2W y copia el contenido de `/firmware`.
4. Enciende el equipo y conéctate a la red `[NOMBRE_AP]`.
5. Abre `http://192.168.4.1` y mira tu radar.

## 📂 Estructura del repositorio

```
├── firmware/      # Driver nRF24, escáner, servidor web
├── web/           # [Página del radar: HTML, CSS, JS]
├── hardware/      # Esquemáticos y PCB en KiCad, BOM
├── mediciones/    # Capturas con archivos fuente
├── docs/          # Informe técnico y manual de usuario
└── media/         # Fotos y videos
```

## 📏 Resultados destacados

- Tiempo de barrido completo: **[X] ms**
- Alcance de detección en línea de vista: **[X] m**
- Dispositivos detectados simultáneamente: **[X]**
- Tiempo de actualización del radar: **[X] s**

## 🗺️ Trabajo futuro

- [ ] Antena direccional o rotación manual para estimar dirección
- [ ] Registro de dispositivos en microSD
- [ ] Vista de espectro y espectrograma en la interfaz
- [ ] PCB propia y carcasa impresa en 3D
- [ ] Exportación de datos en CSV

## 📚 Documentación

- [Informe técnico completo](./docs)
- [Manual de usuario](./docs)
- [Mediciones y archivos fuente](./mediciones)

## 👥 Equipo

| Integrante | Rol |
|---|---|
| [Nombre 1] | [Hardware y electrónica] |
| [Nombre 2] | [Firmware e interfaz web] |
| [Nombre 3] | [Mediciones y validación] |

## 📄 Licencia

Software bajo licencia MIT. Hardware bajo CERN-OHL [o la que elijan].

## 🙏 Agradecimientos

[Docente, institución, comunidad open source, documentación de Nordic y
Raspberry Pi.]
