# app/ingestion/entities.py

KEYWORDS = [
    "OSPF", "BGP", "area", "neighbor", "route", "policy",
    "stub", "backbone", "AS", "import", "export", "redistribute",
    "metric", "LSA", "peering", "session"
]


def extract_entities(text: str):
    found = set()
    for word in KEYWORDS:
        if word.lower() in text.lower():
            found.add(word)
    return list(found)
