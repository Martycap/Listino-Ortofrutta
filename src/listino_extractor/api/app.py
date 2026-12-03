import logging

from contextlib import asynccontextmanager
from threading import Lock

from fastapi import FastAPI

from ..models.docling_manager import download_docling_models
from ..services.document_parser import DocumentParser
from ..storage.document_cache import DocumentCache
from ..services.information_extractor import InformationExtractor

from .extraction_controller import router


logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Inizializzazione del servizio")

    # Download dei modelli Docling, se necessario
    download_docling_models()

    # Inizializzazione del parser
    logger.info("Inizializzazione DocumentParser")
    app.state.document_parser = DocumentParser()

    # Inizializzazione della cache documentale
    logger.info("Inizializzazione DocumentCache")
    app.state.document_cache = DocumentCache(
        app.state.document_parser
    )

    # Download e caricamento del modello LLM
    logger.info("Inizializzazione InformationExtractor")
    app.state.information_extractor = InformationExtractor()

    # Gestione delle richieste concorrenti
    app.state.extraction_lock = Lock()

    logger.info("Servizio inizializzato correttamente")

    try:
        yield

    finally:
        logger.info("Chiusura del servizio")

        app.state.information_extractor.close()

        logger.info("Risorse rilasciate")


app = FastAPI(
    title="Listino Ortofrutta API",
    description="Servizio di estrazione documentale",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(router, prefix="/v1")


@app.get("/health")
def health():
    return {"status": "UP"}