from pathlib import Path

from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import (
    PdfPipelineOptions,
    TableFormerMode,
    RapidOcrOptions,
)
from docling.document_converter import (
    DocumentConverter,
    PdfFormatOption,
)

from ..config import DOCLING_ARTIFACTS_PATH


class DocumentParser:

    def __init__(self):

        options = PdfPipelineOptions()

        options.artifacts_path = DOCLING_ARTIFACTS_PATH

        options.do_ocr = True
        options.ocr_options = RapidOcrOptions()

        options.do_table_structure = True

        options.table_structure_options.mode = (
            TableFormerMode.ACCURATE
        )

        options.table_structure_options.do_cell_matching = True

        self.converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(
                    pipeline_options=options
                )
            }
        )

    def convert_to_markdown(self, pdf_path: Path) -> Path:

        if not pdf_path.is_file():
            raise FileNotFoundError(pdf_path)

        result = self.converter.convert(pdf_path)

        markdown = result.document.export_to_markdown()

        if not markdown.strip():
            raise ValueError("Il documento estratto è vuoto")

        output_path = pdf_path.with_suffix(".md")

        output_path.write_text(markdown, encoding="utf-8")

        return output_path