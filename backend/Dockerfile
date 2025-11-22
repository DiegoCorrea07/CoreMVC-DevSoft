# File: `backend/Dockerfile`
FROM python:3.11-slim
LABEL authors="diego"

WORKDIR /app

# Copia solo requirements primero para aprovechar cache de Docker
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código
COPY . .

ENV PYTHONUNBUFFERED=1
EXPOSE 8000

CMD ["python", "app.py"]