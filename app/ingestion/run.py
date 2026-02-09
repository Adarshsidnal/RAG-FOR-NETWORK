# app/ingestion/run.py

import json
from pathlib import Path
from .parser import parse_pdf, parse_html
from .structure import split_by_titles
from .chunker import build_chunks

RAW_DIR = Path("data/raw_docs")
OUT_FILE = Path("data/processed/chunks.json")


def process_file(path: Path):
    if path.suffix == ".pdf":
        pages = parse_pdf(path)
    elif path.suffix in [".html", ".htm"]:
        pages = parse_html(path)
    else:
        return []

    all_chunks = []
    doc_id = path.stem

    for page in pages:
        sections = split_by_titles(page["text"])
        chunks = build_chunks(doc_id, page["page"], sections)
        all_chunks.extend(chunks)

    return all_chunks


def main():
    OUT_FILE.parent.mkdir(exist_ok=True, parents=True)
    final_chunks = []

    for file in RAW_DIR.iterdir():
        print(f"Processing {file.name}")
        final_chunks.extend(process_file(file))

    with open(OUT_FILE, "w") as f:
        json.dump(final_chunks, f, indent=2)

    print(f"Saved {len(final_chunks)} chunks to {OUT_FILE}")


if __name__ == "__main__":
    main()
