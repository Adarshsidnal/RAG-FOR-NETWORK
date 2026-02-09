# app/ingestion/chunker.py

import uuid
from .entities import extract_entities


def build_chunks(doc_id: str, page_num: int, sections: list):
    chunks = []

    for heading, content in sections:
        chunk = {
            "chunk_id": str(uuid.uuid4()),
            "doc_id": doc_id,
            "section": heading,
            "subsection": "",
            "entities": extract_entities(content),
            "text": content,
            "source": f"page {page_num}",
        }
        chunks.append(chunk)

    return chunks
