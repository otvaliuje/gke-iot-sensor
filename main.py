from fastapi import FastAPI
import os
import random
from datetime import datetime

# Инициализация приложения
app = FastAPI(title="IoT Sensor Microservice")

# Конфигурация из переменных окружения
SENSOR_NAME = os.getenv("SENSOR_NAME", "Unknown_Device_01")
ENVIRONMENT = os.getenv("APP_ENV", "development")

# Путь к файлу, куда мы будем сохранять историю (для PV/PVC в Kubernetes)
LOG_FILE_PATH = os.getenv("LOG_FILE_PATH", "/app/data/sensor_history.log")

# Создаем папку data, если её еще нет (чтобы код не упал с ошибкой)
os.makedirs(os.path.dirname(LOG_FILE_PATH), exist_ok=True)

def save_to_log(data: dict):
    """Функция сохраняет сгенерированные данные в текстовый файл."""
    try:
        with open(LOG_FILE_PATH, "a", encoding="utf-8") as f:
            log_line = f"{data['timestamp']} | {data['sensor_name']} | Temperature: {data['temperature_c']}C | Battery: {data['battery_level_pct']}%\n"
            f.write(log_line)
    except Exception as e:
        print(f"Ошибка записи в лог: {e}")

@app.get("/health")
def health_check():
    """Эндпоинт для проверки жизнеспособности (Healthcheck)."""
    return {"status": "healthy", "environment": ENVIRONMENT}

@app.get("/metrics")
def get_sensor_data():
    """Эндпоинт генерации данных. При каждом вызове данные пишутся в PV."""
    data = {
        "timestamp": datetime.now().isoformat(),
        "sensor_name": SENSOR_NAME,
        "temperature_c": round(random.uniform(10.0, 35.0), 1),
        "battery_level_pct": random.randint(10, 100)
    }
    
    # Сохраняем в наш вечный лог-файл
    save_to_log(data)
    
    return data