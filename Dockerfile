FROM python:3.11-slim
RUN groupadd -r sensor_group && useradd -r -g sensor_group sensor_user
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY --chown=sensor_user:sensor_group main.py .
USER sensor_user
EXPOSE 8000
ENTRYPOINT ["uvicorn", "main:app"]
CMD ["--host", "0.0.0.0", "--port", "8000"]