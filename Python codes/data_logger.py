import csv, os
from config import CSV_FILE

def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            csv.writer(f).writerow(["seq","timestamp","distance","status"])

def log_data(pkt):
    with open(CSV_FILE, "a", newline="") as f:
        csv.writer(f).writerow([pkt["seq"], pkt["ts"], pkt["dist"], pkt["status"]])
