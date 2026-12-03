import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
PROMPTS_DIR = Path(os.getenv("PROMPTS_DIR", "prompts"))
CACHE_DIR = DATA_DIR / "cache"
DOCLING_ARTIFACTS_PATH = Path(
    os.getenv("DOCLING_ARTIFACTS_PATH", "models/docling")
)

LLM_REPO_ID = os.getenv(
    "LLM_REPO_ID",
    "mradermacher/Qwen2-1.5B-ITA-Instruct-GGUF"
)

LLM_QUANTIZATION = os.getenv("LLM_QUANTIZATION", "Q4_K_M")

LLM_CONTEXT_SIZE = int(os.getenv("LLM_CONTEXT_SIZE", "8192"))
LLM_MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "256"))
LLM_THREADS = int(os.getenv("LLM_THREADS", "4"))