import requests
import csv
from datetime import datetime
import time

esp32_ip = "172.20.10.2 "  # your ESP32's IP address
url = f"http://{esp32_ip}/data"
file_name = "sensor_data.csv"

fields = ["timestamp", "temperature", "humidity", "soil_moisture", "pH"]

with open(file_name, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(fields)

print(f"🌱 Fetching live data from ESP32 at {url}")
while True:
    try:
        response = requests.get(url)
        if response.status_code == 200:
            line = response.text.strip()
            print("Received:", line)
            parts = line.split(",")
            if len(parts) == 4:
                temp, hum, soil, ph = parts
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                with open(file_name, "a", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow([timestamp, temp, hum, soil, ph])

        time.sleep(2)

    except KeyboardInterrupt:
        print("Stopped by user")
        break
    except Exception as e:
        print("Error:", e)
        time.sleep(2)
