import os

from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.contract_model import Contract
from app.schemas.contract_schema import (
    ContractResponse,
    ContractListResponse,
    ContractUploadResponse,
    ContractDeleteResponse,
)
from app.services.file_service import save_upload_file


router = APIRouter(
    prefix="/contracts",
    tags=["Contracts"]
)


@router.post(
    "/upload",
    response_model=ContractUploadResponse
)
def upload_contract(
    title: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_path, file_type = save_upload_file(file)

    contract = Contract(
        title=title,
        original_filename=file.filename,
        stored_filename=os.path.basename(file_path),
        file_path=file_path,
        file_type=file_type
    )

    db.add(contract)
    db.commit()
    db.refresh(contract)

    return {
        "message": "Sözleşme başarıyla yüklendi.",
        "contract": contract
    }


@router.get(
    "/",
    response_model=list[ContractListResponse]
)
def get_contracts(db: Session = Depends(get_db)):
    contracts = db.query(Contract).order_by(Contract.created_at.desc()).all()
    return contracts


@router.get(
    "/{contract_id}",
    response_model=ContractResponse
)
def get_contract(
    contract_id: int,
    db: Session = Depends(get_db)
):
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=404,
            detail="Sözleşme bulunamadı."
        )

    return contract


@router.delete(
    "/{contract_id}",
    response_model=ContractDeleteResponse
)
def delete_contract(
    contract_id: int,
    db: Session = Depends(get_db)
):
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=404,
            detail="Sözleşme bulunamadı."
        )

    if contract.file_path and os.path.exists(contract.file_path):
        os.remove(contract.file_path)

    db.delete(contract)
    db.commit()

    return {
        "message": "Sözleşme başarıyla silindi.",
        "contract_id": contract_id
    }