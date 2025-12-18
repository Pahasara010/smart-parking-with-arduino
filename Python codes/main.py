from serial_reader import open_serial
from packet_parser import parse_packet
from data_logger import init_csv, log_data
from live_plot import update_plot

ser = open_serial()
init_csv()

while True:
    line = ser.readline().decode(errors="ignore")
    pkt = parse_packet(line)
    if pkt:
        log_data(pkt)
        update_plot(pkt["seq"], pkt["dist"], pkt["status"])
