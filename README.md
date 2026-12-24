# AI-C3 / YD-ESP32-C3

![GitHub License](https://img.shields.io/github/license/kreier/AI-C3)
![GitHub Release](https://img.shields.io/github/v/release/kreier/AI-C3)

Documentation, schematics, and CircuitPython examples for the **AI-C3** development board — a variant of **VCC-GND Studio's `YD-ESP32-C3`** (`ESP32-C3-MINI-1-N4`, 4 MB flash, dual USB-C, onboard WS2812 NeoPixel on `GPIO8`).

![AI-C3 purple PCB](docs/esp32_c3_aliexpress.jpg)

## Board Identification

Boards sold as **AI-C3** (purple PCB), unbranded clones (black PCB), and **YD-ESP32-C3 2022-V1.3** (black PCB, distributed by TZT / ShengYang) share the **VCC-GND Studio `YD-ESP32-C3-COREBOARD`** design dated January 2022. See [YD-ESP32-C3/README.md](YD-ESP32-C3/README.md) for manufacturing details, photos, and schematics.

![YD-ESP32-C3 hardware overview](YD-ESP32-C3/08_board.png)

## CircuitPython Support Status

- **Dedicated `YD-ESP32-C3` board build:** **Not available** on `circuitpython.org/downloads` (unlike VCC-GND's [YD-RP2040](https://circuitpython.org/board/vcc_gnd_yd_rp2040/) and [YD-ESP32-S3-N16R8](https://circuitpython.org/board/yd_esp32_s3_n16r8/)).
- **Recommended CircuitPython firmware:** Use the official **[Espressif ESP32-C3-DevKitM-1-N4](https://circuitpython.org/board/espressif_esp32c3_devkitm_1_n4/)** build (`espressif_esp32c3_devkitm_1_n4`). It targets the exact same `ESP32-C3-MINI-1-N4` module (4 MB flash, no PSRAM) with the onboard NeoPixel on `GPIO8` and `BOOT` button on `GPIO9`.
- **Important note about the second USB-C port (`USB`):** The earlier assumption in this repo that a separate board definition could expose a `CIRCUITPY` USB mass-storage drive on the second USB-C port is **not possible on ESP32-C3 hardware**. Unlike the ESP32-S2 and ESP32-S3, the **ESP32-C3 has no USB OTG peripheral** — it only has a built-in **USB Serial/JTAG controller** on `GPIO18` (D-) / `GPIO19` (D+).
  - No `CIRCUITPY` drive will mount on either USB-C port in CircuitPython.
  - Both ports provide a serial REPL (`COM` via CH340K/CH343 on `GPIO20`/`GPIO21`, or `USB` via native USB Serial/JTAG on `GPIO18`/`GPIO19`).
  - Use **Web Workflow** ([code.circuitpython.org](https://code.circuitpython.org)), **Thonny**, or `mpremote`/`circup` to upload and edit files.
- **Alternative:** [MicroPython for ESP32-C3](https://micropython.org/download/ESP32_C3/) also runs directly on this board using the generic `ESP32_C3` firmware.

## Hardware Specifications

Verified against [YD-ESP32-C3-CH340-SCH.pdf](YD-ESP32-C3/ESP32-C3-M/YD-ESP32-C3-CH340-SCH.pdf) (`YD-ESP32-C3-COREBOARD`, rev. 2022/1/7):

| Component | Detail |
| :--- | :--- |
| Module | `ESP32-C3-MINI-1-N4` (single-core RISC-V, up to 160 MHz, 4 MB Flash, no PSRAM) |
| Wireless | 2.4 GHz Wi-Fi (802.11 b/g/n) & Bluetooth 5 LE |
| Voltage regulator | `AMS1117-3.3` LDO (5 V → 3.3 V) |
| `COM` USB-C port | USB-to-UART via `CH340K` (or `CH343` on some revisions) → `U0TXD` (`GPIO21`) / `U0RXD` (`GPIO20`) with auto-reset (`DTR`/`RTS` via `SS8050-G`) |
| `USB` USB-C port | Direct native USB Serial/JTAG → `GPIO18` (D-) / `GPIO19` (D+) |
| RGB LED (NeoPixel) | `XL-5050RGBC-WS2812B` on **`GPIO8`** (strapping pin, 10 kΩ pull-up `R7`) |
| Status LEDs | `PWR` (red, 3.3 V), `TX` (`GPIO21`), `RX` (`GPIO20`) |
| Buttons | `BOOT` on **`GPIO9`** (active LOW), `RST` on `CHIP_PU`/`EN` (active LOW) |
| Power protection | Schottky diodes `D26` on both USB-C ports and the 5 V header pin |

> **Correction from earlier notes:** The `BOOT` button on the ESP32-C3 is connected to **`GPIO9`** (not `GPIO0`).

### Pinout Overview

| Left Header (front view, top→bottom) | Right Header (front view, top→bottom) |
| :--- | :--- |
| `GND`, `3V3`, `3V3`, `GPIO2`, `GPIO3`, `GND`, `RST` (`CHIP_PU`), `GND`, `GPIO0`, `GPIO1`, `GPIO10`, `GND`, `5V`, `5V`, `GND` | `GND`, `TX` (`GPIO21`), `RX` (`GPIO20`), `GND`, `GPIO9` (`BOOT`), `GPIO8` (`RGB`), `GND`, `GPIO7`, `GPIO6`, `GPIO5`, `GPIO4`, `GND`, `GPIO18` (D-), `GPIO19` (D+), `GND` |

> **Caution:** All GPIOs are **3.3 V logic only** (not 5 V tolerant). `GPIO2`, `GPIO8`, and `GPIO9` are ESP32-C3 strapping pins—avoid pulling them externally to levels that prevent booting.

## Flashing CircuitPython

1. Download the latest `.bin` firmware for **[ESP32-C3-DevKitM-1-N4](https://circuitpython.org/board/espressif_esp32c3_devkitm_1_n4/)**.
2. Connect the board via the **`COM`** USB-C port (or the **`USB`** port).
3. If auto-reset does not trigger bootloader mode, hold **`BOOT`**, tap **`RST`**, then release **`BOOT`**.
4. Install `esptool` and flash:

```bash
pip install esptool
esptool --chip esp32c3 --port /dev/ttyUSB0 erase-flash
esptool --chip esp32c3 --port /dev/ttyUSB0 --baud 460800 write-flash -z 0x0 adafruit-circuitpython-espressif_esp32c3_devkitm_1_n4-*.bin
```

*(On Windows replace `/dev/ttyUSB0` with your `COMx` port; on Linux using the native `USB` port it is usually `/dev/ttyACM0`.)*

You can also flash directly from a Chromium-based browser via the **Open Installer** button on the [CircuitPython board page](https://circuitpython.org/board/espressif_esp32c3_devkitm_1_n4/).

### Enabling Web Workflow

Since ESP32-C3 does not expose a `CIRCUITPY` USB drive, create a `settings.toml` file (see [examples/settings.toml.example](examples/settings.toml.example)) on the device using Thonny or the REPL:

```toml
CIRCUITPY_WIFI_SSID = "your-wifi-ssid"
CIRCUITPY_WIFI_PASSWORD = "your-wifi-password"
CIRCUITPY_WEB_API_PASSWORD = "your-web-password"
```

After rebooting, the board connects to Wi-Fi and prints its IP address on the serial console. Open [code.circuitpython.org](https://code.circuitpython.org) to edit files and access the REPL wirelessly.

## CircuitPython Examples

Ready-to-use scripts for this board are in [`examples/`](examples/):

- [examples/board_info.py](examples/board_info.py) — Prints board ID, CPU frequency/temperature, free memory, and exposed `board` pins.
- [examples/blink_neopixel.py](examples/blink_neopixel.py) — Cycles colors on the onboard WS2812 RGB LED (`GPIO8`).
- [examples/boot_button_neopixel.py](examples/boot_button_neopixel.py) — Uses the `BOOT` button (`GPIO9`) to switch onboard NeoPixel colors.
- [examples/wifi_scan.py](examples/wifi_scan.py) — Scans nearby 2.4 GHz Wi-Fi networks and prints SSID, RSSI, and channel.
- [examples/settings.toml.example](examples/settings.toml.example) — Template for CircuitPython Web Workflow configuration.

## Reference Images

### Size Chart

![YD-ESP32-C3 dimensions](YD-ESP32-C3/09_size.png)

### Board Variants

![YD-ESP32-C3 black PCB](YD-ESP32-C3/11_board.png)

![Lazada listing](docs/esp32_c3_lazada.jpg)

## Schematics & Vendor Docs

- [YD-ESP32-C3-CH340-SCH.pdf](YD-ESP32-C3/ESP32-C3-M/YD-ESP32-C3-CH340-SCH.pdf) — CH340K schematic (Jan 2022)
- [YD-ESP32-C3-CH343-SCH.pdf](YD-ESP32-C3/ESP32-C3-M/YD-ESP32-C3-CH343-SCH.pdf) — CH343 schematic
- [ESP32-SIZE-metric-dimensions.pdf](YD-ESP32-C3/ESP32-C3-M/ESP32-SIZE-metric-dimensions.pdf) — Metric dimensions
- [ESP32-SIZE-imperial-dimensions.pdf](YD-ESP32-C3/ESP32-C3-M/ESP32-SIZE-imperial-dimensions.pdf) — Imperial dimensions
- Other VCC-GND C3 variants: [ESP32-C3-C](YD-ESP32-C3/ESP32-C3-C/), [ESP32-C3-D](YD-ESP32-C3/ESP32-C3-D/)

## Historical Purchase Links (2023–2024)

Listing URLs and prices may have changed since they were recorded:

- AliExpress: <https://vi.aliexpress.com/item/1005004617322170.html> (~3.12 USD)
- AliExpress (AITEXM ROBOT): <https://vi.aliexpress.com/item/32835521420.html> (~3.85 USD)
- AliExpress (AITEXM ROBOT): <https://vi.aliexpress.com/item/1005004609461716.html> (~2.93 USD)
- AliExpress (TZT 123): <https://vi.aliexpress.com/item/1005006109704334.html>
- Lazada VN: <https://www.lazada.vn/products/esp32-esp32-c3-ai-c3-esp32-c3-devkitm-1-esp32-c3-mini-1-ai-s3-esp32-s3-n16r8-esp32-s3-devkit-c-dual-type-c-usb-development-board-i2429025266-s11992736353.html> (~79,000 VND)

## Related Links

- [Espressif ESP32-C3-DevKitM-1-N4 on CircuitPython](https://circuitpython.org/board/espressif_esp32c3_devkitm_1_n4/)
- [Adafruit QT Py ESP32-C3](https://circuitpython.org/board/adafruit_qtpy_esp32c3/)
- [MicroPython ESP32-C3 downloads](https://micropython.org/download/ESP32_C3/)
- [Ai-Thinker ESP32-C3 docs](https://docs.ai-thinker.com/en/esp32c3) (different board layout)
- [How to add a new board to circuitpython.org](https://learn.adafruit.com/how-to-add-a-new-board-to-the-circuitpython-org-website)
