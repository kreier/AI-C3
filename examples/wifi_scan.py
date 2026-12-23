"""Scan nearby 2.4 GHz Wi-Fi networks on AI-C3 / YD-ESP32-C3."""

import wifi

print("Scanning 2.4 GHz Wi-Fi networks...")
networks = sorted(
    wifi.radio.start_scanning_networks(),
    key=lambda n: n.rssi,
    reverse=True,
)
wifi.radio.stop_scanning_networks()

for net in networks:
    print(f"CH {net.channel:>2} | {net.rssi:>4} dBm | {net.ssid}")

print(f"Found {len(networks)} network(s).")
