import logging
import hashlib

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Request,
    HTTPException,
)


router = APIRouter(tags=["Extraction"])

logger = logging.getLogger(__name__)

MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post("/extract")
def extract(
    request: Request,
    file: UploadFile = File(...),
    product: str = Form(...),
    fields: list[str] = Form(...),
) -> dict[str, str | None]:

    try:

        # Normalizzazione dei campi ricevuti da Swagger
        fields = list(dict.fromkeys(
            key.strip()
            for field in fields
            for key in field.split(",")
            if key.strip()
        ))

        # Validazione input
        if file.content_type != "application/pdf":
            raise HTTPException(
                status_code=415,
                detail="Il file deve essere un PDF",
            )

        if not product.strip() or not fields:
            raise HTTPException(
                status_code=422,
                detail="Prodotto e campi obbligatori",
            )

        # Lettura del PDF caricato
        content = file.file.read(MAX_FILE_SIZE + 1)

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="PDF troppo grande",
            )

        if not content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=422,
                detail="Contenuto PDF non valido",
            )

        print("UPLOADED FILE:", file.filename)
        print("SHA256:", hashlib.sha256(content).hexdigest())
        print("REQUESTED PRODUCT:", product)
        print("REQUESTED FIELDS:", fields)

        document_cache = request.app.state.document_cache
        extractor = request.app.state.information_extractor

        with request.app.state.extraction_lock:

            # Recupero o generazione del Markdown
            markdown_path = (
                document_cache.get_or_create_markdown(
                    content
                )
            )

            print("MARKDOWN PATH:", markdown_path)

            document = markdown_path.read_text(
                encoding="utf-8"
            )

            # Estrazione delle informazioni
            result = extractor.extract(
                document=document,
                product=product,
                fields=fields,
            )

        return result

    except HTTPException:
        raise

    except Exception as exc:

        logger.exception("Errore durante l'estrazione")

        raise HTTPException(
            status_code=500,
            detail="Errore durante l'estrazione",
        ) from exc

    finally:
        file.file.close()