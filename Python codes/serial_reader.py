import serial
from config import PORT, BAUDRATE

def open_serial():
    return serial.Serial(PORT, BAUDRATE, timeout=1)
