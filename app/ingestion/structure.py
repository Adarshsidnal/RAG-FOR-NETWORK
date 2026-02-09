# app/ingestion/structure.py

def is_all_caps(line: str) -> bool:
    letters = [c for c in line if c.isalpha()]
    return letters and all(c.isupper() for c in letters)


def is_title_case(line: str) -> bool:
    line = line.strip()

    if len(line) < 8 or len(line) > 80:
        return False

    if "|" in line:
        return False

    if line.endswith("."):
        return False

    if is_all_caps(line):  # skip banners like IN THIS SECTION
        return False

    words = line.split()

    # Every word starts with uppercase letter
    for w in words:
        if not w[0].isupper():
            return False

    return True


def split_by_titles(text: str):
    lines = text.split("\n")
    sections = []
    current_title = None
    current_text = []

    for line in lines:
        line = line.strip()

        # Skip banners like IN THIS SECTION
        if is_all_caps(line):
            continue

        if is_title_case(line):
            if current_title and current_text:
                sections.append((current_title, "\n".join(current_text).strip()))
                current_text = []
            current_title = line
        else:
            if current_title:
                current_text.append(line)

    if current_title and current_text:
        sections.append((current_title, "\n".join(current_text).strip()))

    return sections
