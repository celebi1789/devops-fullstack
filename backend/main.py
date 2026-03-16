from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from starlette.responses import Response
from prometheus_client import Counter, generate_latest
import psycopg2
import os
import bcrypt
import jwt
from datetime import datetime, timedelta

app = FastAPI()

# --- CORS для frontend ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # на продакшне лучше указать конкретный frontend
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Счётчик запросов ---
REQUESTS = Counter("app_requests_total", "Total requests")

# --- Параметры БД ---
DB_HOST = os.getenv("POSTGRES_HOST", "db")
DB_USER = os.getenv("POSTGRES_USER", "user")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "password")
DB_NAME = os.getenv("POSTGRES_DB", "appdb")
JWT_SECRET = os.getenv("JWT_SECRET", "supersecretkey")  # желательно >=32 байт

# --- Вспомогательная функция для подключения к БД ---
def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS,
        dbname=DB_NAME
    )

# --- Главная страница ---
@app.get("/")
def home():
    REQUESTS.inc()
    return {"message": "Backend is running"}

# --- Эндпоинт для Prometheus ---
@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")

# --- Пример login ---
@app.post("/login")
def login(user: dict):
    username = user.get("username")
    password = user.get("password")

    if not username or not password:
        raise HTTPException(status_code=400, detail="Username and password required")

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT password_hash FROM users WHERE username=%s", (username,))
    result = cur.fetchone()
    cur.close()
    conn.close()

    if not result:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    stored_hash = result[0].encode("utf-8")
    if not bcrypt.checkpw(password.encode("utf-8"), stored_hash):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    # создаём JWT токен на 1 день
    token = jwt.encode(
        {"sub": username, "exp": datetime.utcnow() + timedelta(days=1)},
        JWT_SECRET,
        algorithm="HS256"
    )
    return {"token": token}
