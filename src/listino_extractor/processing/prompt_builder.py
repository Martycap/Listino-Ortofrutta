from ..config import PROMPTS_DIR


class PromptBuilder:

    def build(
        self,
        document: str,
        product: str,
        fields: list[str],
    ) -> list[dict]:

        template = (
            PROMPTS_DIR / "extraction.txt"
        ).read_text(encoding="utf-8")

        user_prompt = template.format(
            document=document,
            product=product,
            fields=", ".join(fields),
        )

        return [
            {
                "role": "user",
                "content": user_prompt,
            }
        ]