from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.contract_model import Contract
from app.schemas.contract_schema import ContractTextExtractionResponse
from app.services.text_extraction_service import extract_text_by_file_type


router = APIRouter(
    prefix="/contracts",
    tags=["Text Extraction"]
)


@router.post(
    "/{contract_id}/extract-text",
    response_model=ContractTextExtractionResponse
)
def extract_contract_text(
    contract_id: int,
    db: Session = Depends(get_db)
):
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=404,
            detail="Sözleşme bulunamadı."
        )

    raw_text, cleaned_text = extract_text_by_file_type(
        file_path=contract.file_path,
        file_type=contract.file_type
    )

    contract.raw_text = raw_text
    contract.cleaned_text = cleaned_text

    db.commit()
    db.refresh(contract)

    preview = cleaned_text[:500] if cleaned_text else ""

    return {
        "message": "Sözleşme metni başarıyla çıkarıldı.",
        "contract_id": contract.id,
        "raw_text_length": len(raw_text),
        "cleaned_text_length": len(cleaned_text),
        "preview": preview
    }