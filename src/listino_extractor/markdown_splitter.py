import re


class MarkdownSplitter:

    def split(self, document: str) -> list[str]:

        sections = re.split(
            r"(?m)(?=^#{1,6}\s+)",
            document,
        )

        return [
            section.strip()
            for section in sections
            if section.strip()
        ]

    def retrieve(
        self,
        document: str,
        query: str,
    ) -> list[str]:

        chunks = self.split(document)

        normalized_query = " ".join(query.casefold().split())

        return [
            chunk
            for chunk in chunks
            if normalized_query in " ".join(
                chunk.casefold().split()
            )
        ]