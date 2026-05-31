import os
import uuid
from pathlib import Path

from fastapi import UploadFile, HTTPException


UPLOAD_DIR = Path("uploads")

ALLOWED_EXTENSIONS = {".pdf", ".txt"}


def ensure_upload_dir_exists() -> None:
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


def get_file_extension(filename: str) -> str:
    return os.path.splitext(filename)[1].lower()


def validate_file(file: UploadFile) -> str:
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Dosya adı bulunamadı."
        )

    extension = get_file_extension(file.filename)

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Sadece PDF ve TXT dosyaları yüklenebilir."
        )

    return extension


def generate_stored_filename(original_filename: str) -> str:
    extension = get_file_extension(original_filename)
    unique_name = uuid.uuid4().hex
    return f"{unique_name}{extension}"


def save_upload_file(file: UploadFile) -> tuple[str, str]:
    ensure_upload_dir_exists()

    extension = validate_file(file)
    stored_filename = generate_stored_filename(file.filename)
    file_path = UPLOAD_DIR / stored_filename

    try:
        with open(file_path, "wb") as buffer:
            buffer.write(file.file.read())

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Dosya kaydedilirken hata oluştu: {str(error)}"
        )

    return str(file_path), extension