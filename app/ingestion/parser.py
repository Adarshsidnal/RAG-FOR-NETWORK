# app/ingestion/parser.py
from pypdf import PdfReader # pyright: ignore[reportMissingImports]
from bs4 import BeautifulSoup # pyright: ignore[reportMissingImports]
from pathlib import Path


def parse_pdf(path: Path) -> list[dict]:
    reader = PdfReader(str(path))
    pages = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            pages.append({"page": i + 1, "text": text})
    return pages


def parse_html(path: Path) -> list[dict]:
    soup = BeautifulSoup(path.read_text(), "lxml")
    texts = soup.get_text("\n")
    return [{"page": 1, "text": texts}]
