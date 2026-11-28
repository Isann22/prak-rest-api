"""Kirim suhu dummy ke API Flask setiap 5 detik."""
import random
import time

import requests

API_URL = "http://127.0.0.1:5000/api/sensors/temperature"

while True:
    temperature = round(random.uniform(24.0, 34.0), 1)
    try:
        response = requests.post(API_URL, json={"temperature": temperature}, timeout=5)
        response.raise_for_status()
        print(f"Terkirim: {temperature} °C | HTTP {response.status_code}")
    except requests.RequestException as error:
        print(f"Gagal mengirim data: {error}")
    time.sleep(5)
