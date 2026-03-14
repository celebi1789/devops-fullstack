FROM python:3.11

WORKDIR /app

COPY backend/ .
RUN pip install fastapi uvicorn psycopg2-binary prometheus_client python-dotenv
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
