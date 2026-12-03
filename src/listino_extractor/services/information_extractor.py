import json

from ..config import LLM_MAX_TOKENS
from ..models.model_manager import load_model
from ..processing.prompt_builder import PromptBuilder
from ..processing.markdown_splitter import MarkdownSplitter


class InformationExtractor:

    def __init__(self):

        self.model = load_model()
        self.prompt_builder = PromptBuilder()
        self.markdown_splitter = MarkdownSplitter()

    def extract(
        self,
        document: str,
        product: str,
        fields: list[str],
    ) -> dict:

        # Selezione delle sezioni pertinenti
        chunks = self.markdown_splitter.retrieve(
            document=document,
            query=product,
        )

        # Costruzione del contesto
        if chunks:
            context = "\n\n".join(chunks)
        else:
            context = document

        # Costruzione del prompt
        messages = self.prompt_builder.build(
            document=context,
            product=product,
            fields=fields,
        )

        schema = {
            "type": "object",
            "properties": {
                field: {
                    "type": ["string", "null"]
                }
                for field in fields
            },
            "required": fields,
            "additionalProperties": False,
        }

        # Inferenza LLM
        response = self.model.create_chat_completion(
            messages=messages,
            temperature=0.0,
            max_tokens=LLM_MAX_TOKENS,
            response_format={
                "type": "json_object",
                "schema": schema,
            },
        )

        content = response["choices"][0]["message"]["content"]


        # Conversione JSON
        result = json.loads(content)

        # Validazione
        if not isinstance(result, dict):
            raise ValueError("Output JSON non valido")

        if set(result) != set(fields):
            raise ValueError(
                "Le chiavi estratte non corrispondono"
            )

        if any(
            value is not None and not isinstance(value, str)
            for value in result.values()
        ):
            raise ValueError("Tipo dei valori non valido")

        return result
    
    def close(self):
        self.model.close()