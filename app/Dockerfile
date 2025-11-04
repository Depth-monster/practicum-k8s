FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /usr/src/app

# Системные зависимости для psycopg2-binary ставить не нужно, но полезно иметь gcc и headers, если что-то допилить
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential curl && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ARG COLOR_SCHEME=light
ENV COLOR_SCHEME="$COLOR_SCHEME"

# gunicorn нормальней, чем голый flask dev server
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
