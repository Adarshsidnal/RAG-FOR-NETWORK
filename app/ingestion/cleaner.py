import re


def remove_in_this_section_block(text: str) -> str:
    pattern = r"IN THIS SECTION.*?(?=\n[A-Z][A-Za-z\s]{10,}\n)"
    return re.sub(pattern, "", text, flags=re.DOTALL)


def remove_toc_lines(text: str) -> str:
    lines = text.split("\n")
    cleaned = []

    for line in lines:
        if re.search(r"\|\s*\d+", line):
            continue
        cleaned.append(line)

    return "\n".join(cleaned)




def fix_line_breaks(text: str) -> str:
    text = re.sub(r"\n(?=[a-z])", " ", text)
    text = re.sub(r"\n+", "\n", text)
    return text.strip()


def clean_text(text: str) -> str:
    text = remove_in_this_section_block(text)
    text = remove_toc_lines(text)
    text = fix_line_breaks(text)
    return text
