from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.contract_model import Contract
from app.models.clause_model import ContractClause
from app.schemas.clause_schema import (
    ClauseResponse,
    ClauseListResponse,
    ClauseSplitResponse,
    ClauseDeleteResponse,
)
from app.services.clause_splitter_service import split_text_into_clauses


router = APIRouter(
    prefix="/contracts",
    tags=["Clauses"]
)


@router.post(
    "/{contract_id}/split-clauses",
    response_model=ClauseSplitResponse
)
def split_contract_into_clauses(
    contract_id: int,
    db: Session = Depends(get_db)
):
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=404,
            detail="Sözleşme bulunamadı."
        )

    if not contract.cleaned_text or not contract.cleaned_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Bu sözleşme için önce metin çıkarma işlemi yapılmalıdır."
        )

    existing_clauses = db.query(ContractClause).filter(
        ContractClause.contract_id == contract_id
    ).all()

    for clause in existing_clauses:
        db.delete(clause)

    parsed_clauses = split_text_into_clauses(contract.cleaned_text)

    if not parsed_clauses:
        raise HTTPException(
            status_code=400,
            detail="Sözleşme metninden madde çıkarılamadı."
        )

    created_clauses = []

    for parsed_clause in parsed_clauses:
        clause = ContractClause(
            contract_id=contract.id,
            clause_number=parsed_clause.get("clause_number"),
            title=parsed_clause.get("title"),
            content=parsed_clause.get("content")
        )

        db.add(clause)
        created_clauses.append(clause)

    db.commit()

    for clause in created_clauses:
        db.refresh(clause)

    return {
        "message": "Sözleşme maddeleri başarıyla çıkarıldı.",
        "contract_id": contract.id,
        "total_clauses": len(created_clauses),
        "clauses": created_clauses
    }


@router.get(
    "/{contract_id}/clauses",
    response_model=list[ClauseListResponse]
)
def get_contract_clauses(
    contract_id: int,
    db: Session = Depends(get_db)
):
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=404,
            detail="Sözleşme bulunamadı."
        )

    clauses = db.query(ContractClause).filter(
        ContractClause.contract_id == contract_id
    ).order_by(ContractClause.id.asc()).all()

    response = []

    for clause in clauses:
        preview = clause.content[:250] + "..." if len(clause.content) > 250 else clause.content

        response.append(
            {
                "id": clause.id,
                "contract_id": clause.contract_id,
                "clause_number": clause.clause_number,
                "title": clause.title,
                "content_preview": preview,
                "created_at": clause.created_at
            }
        )

    return response


@router.delete(
    "/{contract_id}/clauses",
    response_model=ClauseDeleteResponse
)
def delete_contract_clauses(
    contract_id: int,
    db: Session = Depends(get_db)
):
    contract = db.query(Contract).filter(Contract.id == contract_id).first()

    if not contract:
        raise HTTPException(
            status_code=404,
            detail="Sözleşme bulunamadı."
        )

    clauses = db.query(ContractClause).filter(
        ContractClause.contract_id == contract_id
    ).all()

    deleted_count = len(clauses)

    for clause in clauses:
        db.delete(clause)

    db.commit()

    return {
        "message": "Sözleşme maddeleri başarıyla silindi.",
        "contract_id": contract_id,
        "deleted_clause_count": deleted_count
    }