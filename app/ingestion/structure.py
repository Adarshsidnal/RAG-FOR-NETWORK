# app/ingestion/structure.py

import re

HEADING_RE = re.compile(r"^\d+(\.\d+)*\s+.+", re.MULTILINE)


def split_by_headings(text: str):
    matches = list(HEADING_RE.finditer(text))
    sections = []

    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        section_text = text[start:end].strip()
        heading = match.group().strip()
        sections.append((heading, section_text))

    return sections
