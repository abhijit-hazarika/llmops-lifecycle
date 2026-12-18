# Base Python image
FROM python:3.11-slim

# Environment configuration
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV TOKENIZERS_PARALLELISM=false
ENV HF_HOME=/app/hf_cache
ENV OMP_NUM_THREADS=4
ENV MKL_NUM_THREADS=4

# Application working directory
WORKDIR /app

# Create Python virtual environment
RUN python -m venv /opt/venv

# Activate virtual environment through PATH
ENV PATH="/opt/venv/bin:$PATH"

# Upgrade pip
RUN pip install --no-cache-dir --upgrade pip

# Install CPU-only PyTorch
RUN pip install --no-cache-dir \
    --default-timeout=180 \
    --retries=10 \
    torch \
    --index-url https://download.pytorch.org/whl/cpu

# Copy dependency configuration
COPY requirements.txt .

# Install application dependencies
RUN pip install --no-cache-dir \
    --default-timeout=180 \
    --retries=10 \
    --index-url https://pypi.org/simple \
    -r requirements.txt

# Copy application source code
COPY . .

# Create model cache directory
RUN mkdir -p /app/hf_cache

# Expose FastAPI and Gradio ports
EXPOSE 8000 7860

# Start application
CMD ["python", "start.py"]