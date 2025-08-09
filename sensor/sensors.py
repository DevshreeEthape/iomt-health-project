import requests
import time
import random

FOG_URL = "http://127.0.0.1:5000/data"  # Fog endpoint

def generate_data():
    return {
        "patient_id": random.randint(1000, 2000),
        "heart_rate": random.randint(60, 120),
        "oxygen_level": round(random.uniform(90, 100), 1),
        "temperature": round(random.uniform(36.0, 38.5), 1)
    }

if __name__ == "__main__":
    while True:
        data = generate_data()
        print(f"Sensor sending: {data}")
        try:
            res = requests.post(FOG_URL, json=data)
            print("Fog response:", res.text)
        except Exception as e:
            print("Error:", e)
        time.sleep(5)
