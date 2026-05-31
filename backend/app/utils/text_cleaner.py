import re


def clean_text(text: str) -> str:
    if not text:
        return ""

    # Satır sonlarını normalize et
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Tab karakterlerini boşluk yap
    text = text.replace("\t", " ")

    # Birden fazla boşluğu teke indir
    text = re.sub(r"[ ]+", " ", text)

    # Üçten fazla boş satırı iki satıra indir
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Satır başı ve sonu boşluklarını temizle
    lines = [line.strip() for line in text.split("\n")]

    # Boşlukları toparla
    cleaned = "\n".join(lines).strip()

    return cleaned