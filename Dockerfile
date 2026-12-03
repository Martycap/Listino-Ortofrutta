FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONPATH=/app/src

# Percorsi delle risorse
ENV DOCLING_ARTIFACTS_PATH=/models/docling
ENV HF_HOME=/models/huggingface
ENV DATA_DIR=/app/data
ENV PROMPTS_DIR=/app/prompts

# Dipendenze di sistema
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    libgl1 \
    libglib2.0-0 \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Dipendenze Python
COPY requirements.txt .

RUN pip install --no-cache-dir \
    torch torchvision \
    --index-url https://download.pytorch.org/whl/cpu

RUN pip install --no-cache-dir -r requirements.txt

# Creazione delle directory
RUN mkdir -p /models /app/data

# Codice applicativo
COPY src/ ./src/
COPY prompts/ ./prompts/

EXPOSE 8000

CMD ["uvicorn", "listino_extractor.api.app:app", \
     "--host", "0.0.0.0", \
     "--port", "8000", \
     "--workers", "1"]