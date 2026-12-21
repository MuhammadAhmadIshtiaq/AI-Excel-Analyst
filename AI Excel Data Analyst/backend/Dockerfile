# ==============================================================================
# Tier 2: Backend (FastAPI with Uvicorn)
# ==============================================================================

# Official lightweight Python base image
FROM python:3.11-slim

# Prevent Python from writing .pyc files and buffer stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Set container working directory
WORKDIR /app

# Install minimal system dependencies (curl for healthchecks and utilities)
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency definition first for optimal Docker layer caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the backend source code
COPY . .

# Ensure upload directory exists for dataset uploads
RUN mkdir -p uploads

# Expose FastAPI default port
EXPOSE 8000

# Run FastAPI app with Uvicorn matching main.py's app instance
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
