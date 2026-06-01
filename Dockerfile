# 1. Базовый образ (основан на Debian)
FROM python:3.11-slim

# Паспорт образа
LABEL maintainer="khaliollina.damina@gmail.com"

# 2. Создаем группу и пользователя (этот слой закешируется навсегда)
RUN groupadd -r sensor_group && useradd -r -g sensor_group sensor_user

# 3. Устанавливаем рабочую директорию (создастся автоматически)
WORKDIR /app

# 4. Копируем зависимости и устанавливаем их (pip уже встроен в образ python)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Копируем наш код и СРАЗУ передаем права пользователю sensor_user
COPY --chown=sensor_user:sensor_group main.py .

# 6. ПЕРЕКЛЮЧАТЕЛЬ: далее все команды будут выполняться от имени sensor_user
USER sensor_user

# 7. Документируем порт
EXPOSE 8000

# 8. Запускаем приложение
# ПРОФЕССИЯ: Мы железно запускаем сервер uvicorn с нашим приложением
ENTRYPOINT ["uvicorn", "main:app"]

# ЗАДАНИЕ ПО УМОЛЧАНИЮ: Запускаемся на порту 8000 и слушаем все интерфейсы
CMD ["--host", "0.0.0.0", "--port", "8000"]