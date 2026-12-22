# Dockerfile
FROM python:3.14-slim

WORKDIR /srv/app
COPY requirements.txt .
RUN pip install --break-system-package  --no-cache-dir -r requirements.txt

COPY app ./app
COPY scripts ./scripts
COPY app/ui ./app/ui
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]