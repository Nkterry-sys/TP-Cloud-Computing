# ---------- Build stage ----------
FROM python:3.12-alpine AS builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ---------- Runtime stage ----------
FROM python:3.12-alpine

WORKDIR /app

# Sécurité : utilisateur non-root
RUN addgroup -S app && adduser -S app -G app

# Copier les libs installées
COPY --from=builder /usr/local /usr/local

# Copier le code
COPY app ./app

USER app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
