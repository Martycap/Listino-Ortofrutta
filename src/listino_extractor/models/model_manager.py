import sys
import logging
from functools import lru_cache

from huggingface_hub import snapshot_download
from pathlib import Path

from ..config import (
    LLM_REPO_ID,
    LLM_QUANTIZATION,
    LLM_CONTEXT_SIZE,
    LLM_THREADS,
)

logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def download_model() -> Path:

    pattern = f"*{LLM_QUANTIZATION}.gguf"

    try:
        folder = snapshot_download(
            repo_id=LLM_REPO_ID,
            allow_patterns=[pattern],
            local_files_only=True,
        )

    except Exception:
        logger.info("Download del modello LLM")

        folder = snapshot_download(
            repo_id=LLM_REPO_ID,
            allow_patterns=[pattern],
        )

    files = list(Path(folder).glob(pattern))

    if len(files) != 1:
        raise RuntimeError(
            "Impossibile identificare un unico modello GGUF"
        )

    return files[0]


@lru_cache(maxsize=1)
def load_model():

    from llama_cpp import Llama

    model_path = download_model()

    return Llama(
        model_path=str(model_path),
        n_ctx=LLM_CONTEXT_SIZE,
        n_threads=LLM_THREADS,
        n_gpu_layers=0,
        verbose=False,
    )

if __name__ == "__main__":

    logging.basicConfig(level=logging.INFO)

    if "--download" in sys.argv:
        download_model()