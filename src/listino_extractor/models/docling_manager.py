import logging
import subprocess

from ..config import DOCLING_ARTIFACTS_PATH


logger = logging.getLogger(__name__)


def download_docling_models():

    DOCLING_ARTIFACTS_PATH.mkdir(
        parents=True,
        exist_ok=True,
    )

    ready_file = DOCLING_ARTIFACTS_PATH / ".ready"

    if ready_file.is_file():
        logger.info("Modelli Docling già disponibili")
        return

    logger.info("Download dei modelli Docling")

    subprocess.run(
        [
            "docling-tools",
            "models",
            "download",
            "--output-dir",
            str(DOCLING_ARTIFACTS_PATH),
            "layout",
            "tableformer",
            "rapidocr",
        ],
        check=True,
    )

    ready_file.touch()

    logger.info("Download dei modelli Docling completato")