import time
import csv
import psutil

def log_metrics(csv_path="edge_logs_no_gpu.csv", seconds=600, interval=1.0):
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "CPU%", "RAM%", "Battery%"])

        psutil.cpu_percent(interval=None)

        for _ in range(int(seconds / interval)):
            timestamp = time.time()
            cpu = psutil.cpu_percent(interval=None)
            ram = psutil.virtual_memory().percent
            battery = psutil.sensors_battery()
            batt = battery.percent if battery else "N/A"

            writer.writerow([timestamp, cpu, ram, batt])
            print(timestamp, cpu, ram, batt)
            time.sleep(interval)

if name == "main":
    log_metrics(seconds=6000000, interval=1)
