import re
from typing import Optional


def normalize_clause_text(text: str) -> str:
    if not text:
        return ""

    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_clause_number_and_title(header: str) -> tuple[Optional[str], Optional[str]]:
    header = header.strip()

    patterns = [
        r"^(MADDE|Madde|madde)\s+(\d+[A-Za-z]?)\s*[-–:.)]?\s*(.*)$",
        r"^(ARTICLE|Article|article)\s+(\d+[A-Za-z]?)\s*[-–:.)]?\s*(.*)$",
        r"^(\d+(?:\.\d+)*)\s*[-–:.)]\s*(.*)$",
    ]

    for pattern in patterns:
        match = re.match(pattern, header)

        if match:
            if len(match.groups()) == 3:
                clause_number = match.group(2)
                title = match.group(3).strip() or None
                return clause_number, title

            if len(match.groups()) == 2:
                clause_number = match.group(1)
                title = match.group(2).strip() or None
                return clause_number, title

    return None, header if header else None


def split_text_into_clauses(text: str) -> list[dict]:
    text = normalize_clause_text(text)

    if not text:
        return []

    clause_header_pattern = re.compile(
        r"(?im)^("
        r"(?:MADDE|Madde|madde)\s+\d+[A-Za-z]?\s*[-–:.)]?.*"
        r"|(?:ARTICLE|Article|article)\s+\d+[A-Za-z]?\s*[-–:.)]?.*"
        r"|\d+(?:\.\d+)*\s*[-–:.)]\s+.*"
        r")$"
    )

    matches = list(clause_header_pattern.finditer(text))

    if not matches:
        return [
            {
                "clause_number": "1",
                "title": "Tam Metin",
                "content": text
            }
        ]

    clauses = []

    for index, match in enumerate(matches):
        header = match.group(1).strip()
        start = match.start()

        if index + 1 < len(matches):
            end = matches[index + 1].start()
        else:
            end = len(text)

        full_clause_text = text[start:end].strip()

        clause_number, title = extract_clause_number_and_title(header)

        clauses.append(
            {
                "clause_number": clause_number,
                "title": title,
                "content": full_clause_text
            }
        )

    return clauses