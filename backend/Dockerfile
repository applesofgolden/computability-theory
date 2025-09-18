# Minimal Dockerfile for Cloud Run
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080

# Install system deps (optional: build tools for uvicorn extras already wheels)
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies first (better layer caching)
COPY backend/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy application code and course content into image
COPY backend/app /app/app
# Expect build context to be the course directory so module-*.md are available
# e.g., docker build -f backend/Dockerfile .
COPY module-*.md /app/

EXPOSE 8080

# Start FastAPI via uvicorn on Cloud Run-provided $PORT
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "${PORT}"]

