from fastapi import FastAPI
from prometheus_client import Counter, generate_latest
from starlette.responses import Response
import psycopg2
import os

app = FastAPI()

# Счётчик запросов для мониторинга
REQUESTS = Counter("app_requests_total", "Total requests")

# Параметры подключения к базе
DB_HOST = os.getenv("POSTGRES_HOST", "db")
DB_USER = os.getenv("POSTGRES_USER", "user")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "password")
DB_NAME = os.getenv("POSTGRES_DB", "appdb")

@app.get("/")
def home():
    REQUESTS.inc()
    return {"message": "Backend is running"}

@app.get("/metrics")
def metrics():
    # Отдаём метрики для Prometheus
    return Response(generate_latest(), media_type="text/plain")
