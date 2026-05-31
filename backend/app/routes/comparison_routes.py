from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.contract_model import Contract
from app.models.comparison_model import Comparison
from app.schemas.comparison_schema import (
    ComparisonCreateRequest,
    ComparisonCreateResponse,
    ComparisonResponse,
    ComparisonListResponse,
    ComparisonDeleteResponse,
)
from app.services.comparison_service import (
    calculate_overall_similarity,
    generate_basic_summary,
)


router = APIRouter(
    prefix="/comparisons",
    tags=["Comparisons"]
)


@router.post(
    "/",
    response_model=ComparisonCreateResponse
)
def create_comparison(
    request: ComparisonCreateRequest,
    db: Session = Depends(get_db)
):
    if request.contract_a_id == request.contract_b_id:
        raise HTTPException(
            status_code=400,
            detail="Aynı sözleşme kendisiyle karşılaştırılamaz."
        )

    contract_a = db.query(Contract).filter(
        Contract.id == request.contract_a_id
    ).first()

    contract_b = db.query(Contract).filter(
        Contract.id == request.contract_b_id
    ).first()

    if not contract_a:
        raise HTTPException(
            status_code=404,
            detail="Birinci sözleşme bulunamadı."
        )

    if not contract_b:
        raise HTTPException(
            status_code=404,
            detail="İkinci sözleşme bulunamadı."
        )

    if not contract_a.cleaned_text or not contract_a.cleaned_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Birinci sözleşme için önce metin çıkarma işlemi yapılmalıdır."
        )

    if not contract_b.cleaned_text or not contract_b.cleaned_text.strip():
        raise HTTPException(
            status_code=400,
            detail="İkinci sözleşme için önce metin çıkarma işlemi yapılmalıdır."
        )

    similarity_score, common_word_count, different_word_count = calculate_overall_similarity(
        contract_a.cleaned_text,
        contract_b.cleaned_text
    )

    summary = generate_basic_summary(
        similarity_score=similarity_score,
        common_word_count=common_word_count,
        different_word_count=different_word_count
    )

    comparison = Comparison(
        contract_a_id=contract_a.id,
        contract_b_id=contract_b.id,
        similarity_score=similarity_score,
        common_word_count=common_word_count,
        different_word_count=different_word_count,
        summary=summary
    )

    db.add(comparison)
    db.commit()
    db.refresh(comparison)

    return {
        "message": "Sözleşmeler başarıyla karşılaştırıldı.",
        "comparison": comparison
    }


@router.get(
    "/",
    response_model=list[ComparisonListResponse]
)
def get_comparisons(db: Session = Depends(get_db)):
    comparisons = db.query(Comparison).order_by(
        Comparison.created_at.desc()
    ).all()

    return comparisons


@router.get(
    "/{comparison_id}",
    response_model=ComparisonResponse
)
def get_comparison(
    comparison_id: int,
    db: Session = Depends(get_db)
):
    comparison = db.query(Comparison).filter(
        Comparison.id == comparison_id
    ).first()

    if not comparison:
        raise HTTPException(
            status_code=404,
            detail="Karşılaştırma sonucu bulunamadı."
        )

    return comparison


@router.delete(
    "/{comparison_id}",
    response_model=ComparisonDeleteResponse
)
def delete_comparison(
    comparison_id: int,
    db: Session = Depends(get_db)
):
    comparison = db.query(Comparison).filter(
        Comparison.id == comparison_id
    ).first()

    if not comparison:
        raise HTTPException(
            status_code=404,
            detail="Karşılaştırma sonucu bulunamadı."
        )

    db.delete(comparison)
    db.commit()

    return {
        "message": "Karşılaştırma sonucu başarıyla silindi.",
        "comparison_id": comparison_id
    }