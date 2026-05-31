from pathlib import Path

from fastapi import HTTPException
from pypdf import PdfReader

from app.utils.text_cleaner import clean_text


def extract_text_from_txt(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        raise HTTPException(
            status_code=404,
            detail="Dosya bulunamadı."
        )

    if path.stat().st_size == 0:
        raise HTTPException(
            status_code=400,
            detail="TXT dosyası boş. Lütfen içinde metin bulunan bir sözleşme dosyası yükleyin."
        )

    try:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(encoding="latin-1")

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="TXT dosyası okundu fakat içinde çıkarılabilir metin bulunamadı."
            )

        return text

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"TXT dosyası okunurken hata oluştu: {str(error)}"
        )


def extract_text_from_pdf(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        raise HTTPException(
            status_code=404,
            detail="Dosya bulunamadı."
        )

    if path.stat().st_size == 0:
        raise HTTPException(
            status_code=400,
            detail="PDF dosyası boş. Lütfen geçerli bir sözleşme dosyası yükleyin."
        )

    try:
        reader = PdfReader(str(path))
        text_parts = []

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text_parts.append(page_text)

        extracted_text = "\n\n".join(text_parts)

        if not extracted_text.strip():
            raise HTTPException(
                status_code=400,
                detail=(
                    "PDF içinden metin çıkarılamadı. "
                    "Bu dosya taranmış görüntü olabilir. OCR desteği sonraki sürümlerde eklenecek."
                )
            )

        return extracted_text

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"PDF dosyası okunurken hata oluştu: {str(error)}"
        )


def extract_text_by_file_type(file_path: str, file_type: str) -> tuple[str, str]:
    if file_type == ".txt":
        raw_text = extract_text_from_txt(file_path)

    elif file_type == ".pdf":
        raw_text = extract_text_from_pdf(file_path)

    else:
        raise HTTPException(
            status_code=400,
            detail="Desteklenmeyen dosya türü."
        )

    cleaned_text = clean_text(raw_text)

    if not cleaned_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Temizlenmiş metin boş döndü. Dosya içeriği uygun değil."
        )

    return raw_text, cleaned_text