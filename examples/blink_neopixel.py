"""Cycle colors on the onboard WS2812 NeoPixel (GPIO8) of AI-C3 / YD-ESP32-C3.

Requires the `neopixel` library in /lib (available in the CircuitPython Bundle).
"""

import time
import board
import neopixel

# Onboard WS2812 is wired to GPIO8 on both AI-C3 and YD-ESP32-C3.
pixel_pin = getattr(board, "NEOPIXEL", board.IO8)
pixel = neopixel.NeoPixel(pixel_pin, 1, brightness=0.15, auto_write=True)

COLORS = (
    (255, 0, 0),    # Red
    (0, 255, 0),    # Green
    (0, 0, 255),    # Blue
    (255, 165, 0),  # Amber
    (128, 0, 255),  # Purple
    (0, 0, 0),      # Off
)

while True:
    for color in COLORS:
        pixel[0] = color
        time.sleep(0.5)
