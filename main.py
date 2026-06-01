from fastapi import FastAPI
import os
import random
from datetime import datetime

app = FastAPI(title="Akill Kampus Sensoru")

SENSOR_NAME = os.getenv("SENSOR_NAME", "Kampus_Ana_Giris_Sensoru")
LOG_FILE_PATH = os.getenv("LOG_FILE_PATH", "/app/data/sensor_history.log")
os.makedirs(os.path.dirname(LOG_FILE_PATH), exist_ok=True)

def save_to_log(data: dict):
    try:
        with open(LOG_FILE_PATH, "a", encoding="utf-8") as f:
            f.write(f"{data['timestamp']} | {data['sensor_name']} | Sicaklik: {data['temperature_c']}C | Batarya: {data['battery_level_pct']}%\n")
    except Exception:
        pass

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/metrics")
def get_sensor_data():
    data = {
        "timestamp": datetime.now().isoformat(),
        "sensor_name": SENSOR_NAME,
        "temperature_c": round(random.uniform(10.0, 35.0), 1),
        "battery_level_pct": random.randint(10, 100)
    }
    save_to_log(data)
    return data