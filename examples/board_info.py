"""Print board, CPU, memory, and pin information for AI-C3 / YD-ESP32-C3."""

import gc
import board
import microcontroller

print("Board ID:     ", board.board_id)
print("CPU frequency:", microcontroller.cpu.frequency // 1_000_000, "MHz")
print("CPU temp:     ", f"{microcontroller.cpu.temperature:.1f} C")
print("Free memory:  ", gc.mem_free(), "bytes")
print("Available pins:", ", ".join(sorted(dir(board))))
