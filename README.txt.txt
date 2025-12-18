Smart Parking Bay Monitor - Real-Time Ultrasonic + Zigbee Project
───────────────────────────────────────────────────────────────
Hardware:
- Arduino Uno
- HC-SR04 Ultrasonic Sensor
- 2× Parallax XBee USB Adapter (#32400)
- XBee S2C/S3 modules (Zigbee)

Wiring:
XBee Adapter → Arduino Uno
5V_IN → 5V
VSS   → GND
DOUT  → D0 (RX)
DIN   → D1 (TX)
SLPn  → D4

HC-SR04 → Arduino
VCC → 5V, GND → GND, Trig → D9, Echo → D8

Instructions:
1. Upload Smart_Parking_Node.ino (remove D0/D1 wires before upload!)
2. Reconnect D0/D1 after upload
3. Run gateway_plotter.py (change COM port)
4. Watch live plot + CSV log