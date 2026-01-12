FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app /app/app
COPY scripts /app/scripts

# 🔑 COPY THE PRE-INGESTED VECTOR STORE
COPY vector_store /vector_store

EXPOSE 10000

CMD ["uvicorn", "app.api:app", "--host", "0.0.0.0", "--port", "10000"]