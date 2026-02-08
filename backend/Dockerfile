# Use Python 3.11 slim image for smaller size
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy poetry lock file and pyproject.toml
COPY pyproject.toml uv.lock* ./

# Install Python dependencies
RUN pip install --upgrade pip && \
    pip install uv && \
    pip install "fastapi>=0.104.0" "uvicorn[standard]>=0.24.0" "sqlmodel>=0.0.11" "pydantic>=2.4.2" "better-auth>=0.0.1b11" "psycopg2-binary>=2.9.9" "python-dotenv>=1.0.0" "python-jose>=3.3.0" "passlib[argon2]>=1.7.4" "python-multipart>=0.0.6" "email-validator>=2.1.0" "httpx>=0.25.0" "openai>=1.0.0" "openai-agents>=0.4.0"

# Copy project
COPY src/ ./src/
COPY init_db.py ./
COPY .env.example ./

# Create non-root user
RUN adduser --disabled-password --gecos '' appuser && \
    chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]