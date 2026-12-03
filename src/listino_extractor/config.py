import os
from pathlib import Path


DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
CACHE_DIR = DATA_DIR / "cache"

# Prompts
PROMPTS_DIR = Path(os.getenv("PROMPTS_DIR", "/app/prompts"))

# Docling
DOCLING_ARTIFACTS_PATH = Path(
    os.getenv("DOCLING_ARTIFACTS_PATH", "/models/docling")
)

# LLM configuration
LLM_REPO_ID = os.getenv(
    "LLM_REPO_ID",
    "Qwen/Qwen2.5-3B-Instruct-GGUF"
)

LLM_QUANTIZATION = os.getenv("LLM_QUANTIZATION", "q4_k_m")

LLM_CONTEXT_SIZE = int(os.getenv("LLM_CONTEXT_SIZE", "8192"))
LLM_MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "256"))
LLM_THREADS = int(os.getenv("LLM_THREADS", "4"))