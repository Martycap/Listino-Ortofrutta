import hashlib
from pathlib import Path

from ..config import CACHE_DIR
from ..services.document_parser import DocumentParser


class DocumentCache:

    def __init__(self, document_parser: DocumentParser):

        self.document_parser = document_parser
        self.cache_dir = CACHE_DIR

        self.cache_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def get_or_create_markdown(
        self,
        content: bytes,
    ) -> Path:

        document_hash = hashlib.sha256(content).hexdigest()

        document_dir = self.cache_dir / document_hash

        document_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        pdf_path = document_dir / "document.pdf"
        markdown_path = document_dir / "document.md"

        if (
            markdown_path.is_file()
            and markdown_path.stat().st_size > 0
        ):

            print("CACHE HIT:", document_hash)

            return markdown_path

        print("CACHE MISS:", document_hash)

        pdf_path.write_bytes(content)

        return self.document_parser.convert_to_markdown(
            pdf_path
        )
        