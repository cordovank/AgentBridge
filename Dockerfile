FROM python:3.12-slim

# Prevent Python from writing .pyc files and enable stdout logging
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (minimal)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install dependencies
COPY pyproject.toml uv.lock ./
RUN pip install --no-cache-dir uv \
    && uv sync --frozen --no-dev

# Copy application code
COPY app ./agentbridge

# Expose API port
EXPOSE 8080

# Run FastAPI app
CMD ["uv", "run", "uvicorn", "agentbridge.main:app", "--host", "0.0.0.0", "--port", "8080"]
