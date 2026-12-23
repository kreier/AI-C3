"""Cycle the onboard NeoPixel (GPIO8) each time the BOOT button (GPIO9) is pressed.

Requires the `neopixel` library in /lib (available in the CircuitPython Bundle).
"""

import time
import board
import digitalio
import neopixel

button_pin = getattr(board, "BUTTON", board.IO9)
button = digitalio.DigitalInOut(button_pin)
button.direction = digitalio.Direction.INPUT
button.pull = digitalio.Pull.UP  # BOOT button pulls GPIO9 LOW when pressed

pixel_pin = getattr(board, "NEOPIXEL", board.IO8)
pixel = neopixel.NeoPixel(pixel_pin, 1, brightness=0.2, auto_write=True)

COLORS = (
    (0, 0, 0),      # Off
    (255, 0, 0),    # Red
    (0, 255, 0),    # Green
    (0, 0, 255),    # Blue
    (255, 255, 255),  # White
)

index = 0
last_pressed = False
pixel[0] = COLORS[index]

print("Press BOOT (GPIO9) to cycle the NeoPixel color.")

while True:
    pressed = not button.value
    if pressed and not last_pressed:
        index = (index + 1) % len(COLORS)
        pixel[0] = COLORS[index]
        print("Color ->", COLORS[index])
        time.sleep(0.05)  # simple debounce
    last_pressed = pressed
    time.sleep(0.01)
