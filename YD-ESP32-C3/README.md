# AI-C3 / YD-ESP32-C3 — Manufacturer Notes

In early 2023 I got a board with the name **AI-C3** silkscreened on it:

![AI-C3](../docs/esp32_c3_aliexpress.jpg)

It is still commonly sold under this marking on AliExpress. In early 2024 I also received an unbranded version with no name silkscreened on the PCB, and later found a listing by ShenYang TZT with **YD-ESP32-C3** silkscreened on the back. This matches the naming scheme of **VCC-GND Studio**. At the time it was not listed on [their main website](http://vcc-gnd.com/) but on their backup server (`http://124.222.62.86/yd-data/YD-ESP32-C3/`, may be offline).

![YD-ESP32-C3 board](11_board.png)

For CircuitPython support status, pinout, flashing instructions, and code examples, see the main [README.md](../README.md) and [`examples/`](../examples/).

## AliExpress (TZT 123)

Historical listing from TZT 123:

<https://vi.aliexpress.com/item/1005006109704334.html>

## Source Data from VCC-GND

- [ESP32-C3-C schematics](ESP32-C3-C/ESP32-C3-C-SCH.pdf) and [YD-ESP32-C3 CH340 schematic](ESP32-C3-M/YD-ESP32-C3-CH340-SCH.pdf) were created in January 2022.
- The bundled MicroPython test for the onboard WS2812 NeoPixel connected to `GPIO8` (`ESP32-C3-M/micropython-py-w2812.rar`) is dated November 26, 2021.

## Distributor: TZT / ShengYang

Not sure whether these are different names for the same company operating out of Hong Kong/Shenzhen.

![TZT](TZT.png) ![Sheng Yang](ShengYang.png)

See [their company video](TZT.mp4).
