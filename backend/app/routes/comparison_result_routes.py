from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.comparison_model import Comparison
from app.models.clause_model import ContractClause
from app.models.comparison_result_model import ComparisonResult
from app.schemas.comparison_result_schema import (
    ClauseAnalysisCreateResponse,
    ComparisonResultDetailResponse,
    ComparisonResultDeleteResponse,
)
from app.services.clause_comparison_service import build_clause_comparison_results


router = APIRouter(
    prefix="/comparisons",
    tags=["Comparison Results"]
)


@router.post(
    "/{comparison_id}/clause-analysis",
    response_model=ClauseAnalysisCreateResponse
)
def create_clause_analysis(
    comparison_id: int,
    db: Session = Depends(get_db)
):
    comparison = db.query(Comparison).filter(
        Comparison.id == comparison_id
    ).first()

    if not comparison:
        raise HTTPException(
            status_code=404,
            detail="Karşılaştırma bulunamadı."
        )

    clauses_a = db.query(ContractClause).filter(
        ContractClause.contract_id == comparison.contract_a_id
    ).order_by(ContractClause.id.asc()).all()

    clauses_b = db.query(ContractClause).filter(
        ContractClause.contract_id == comparison.contract_b_id
    ).order_by(ContractClause.id.asc()).all()

    if not clauses_a:
        raise HTTPException(
            status_code=400,
            detail="Birinci sözleşme için önce madde ayırma işlemi yapılmalıdır."
        )

    if not clauses_b:
        raise HTTPException(
            status_code=400,
            detail="İkinci sözleşme için önce madde ayırma işlemi yapılmalıdır."
        )

    existing_results = db.query(ComparisonResult).filter(
        ComparisonResult.comparison_id == comparison_id
    ).all()

    for result in existing_results:
        db.delete(result)

    parsed_results = build_clause_comparison_results(
        clauses_a=clauses_a,
        clauses_b=clauses_b
    )

    created_results = []

    for parsed_result in parsed_results:
        result = ComparisonResult(
            comparison_id=comparison.id,
            clause_a_id=parsed_result.get("clause_a_id"),
            clause_b_id=parsed_result.get("clause_b_id"),
            similarity_score=parsed_result.get("similarity_score"),
            match_status=parsed_result.get("match_status"),
            risk_level=parsed_result.get("risk_level"),
            difference_summary=parsed_result.get("difference_summary")
        )

        db.add(result)
        created_results.append(result)

    db.commit()

    for result in created_results:
        db.refresh(result)

    high_risk_count = len([
        result for result in created_results
        if result.risk_level == "HIGH"
    ])

    medium_risk_count = len([
        result for result in created_results
        if result.risk_level == "MEDIUM"
    ])

    low_risk_count = len([
        result for result in created_results
        if result.risk_level == "LOW"
    ])

    return {
        "message": "Madde bazlı karşılaştırma başarıyla oluşturuldu.",
        "comparison_id": comparison.id,
        "total_results": len(created_results),
        "high_risk_count": high_risk_count,
        "medium_risk_count": medium_risk_count,
        "low_risk_count": low_risk_count,
        "results": created_results
    }


@router.get(
    "/{comparison_id}/results",
    response_model=list[ComparisonResultDetailResponse]
)
def get_clause_analysis_results(
    comparison_id: int,
    db: Session = Depends(get_db)
):
    comparison = db.query(Comparison).filter(
        Comparison.id == comparison_id
    ).first()

    if not comparison:
        raise HTTPException(
            status_code=404,
            detail="Karşılaştırma bulunamadı."
        )

    results = db.query(ComparisonResult).filter(
        ComparisonResult.comparison_id == comparison_id
    ).order_by(ComparisonResult.id.asc()).all()

    response = []

    for result in results:
        clause_a = result.clause_a
        clause_b = result.clause_b

        response.append(
            {
                "id": result.id,
                "comparison_id": result.comparison_id,

                "clause_a_id": result.clause_a_id,
                "clause_b_id": result.clause_b_id,

                "clause_a_number": clause_a.clause_number if clause_a else None,
                "clause_a_title": clause_a.title if clause_a else None,
                "clause_a_preview": clause_a.content[:300] if clause_a else None,

                "clause_b_number": clause_b.clause_number if clause_b else None,
                "clause_b_title": clause_b.title if clause_b else None,
                "clause_b_preview": clause_b.content[:300] if clause_b else None,

                "similarity_score": result.similarity_score,
                "match_status": result.match_status,
                "risk_level": result.risk_level,
                "difference_summary": result.difference_summary,
                "created_at": result.created_at
            }
        )

    return response


@router.delete(
    "/{comparison_id}/results",
    response_model=ComparisonResultDeleteResponse
)
def delete_clause_analysis_results(
    comparison_id: int,
    db: Session = Depends(get_db)
):
    comparison = db.query(Comparison).filter(
        Comparison.id == comparison_id
    ).first()

    if not comparison:
        raise HTTPException(
            status_code=404,
            detail="Karşılaştırma bulunamadı."
        )

    results = db.query(ComparisonResult).filter(
        ComparisonResult.comparison_id == comparison_id
    ).all()

    deleted_count = len(results)

    for result in results:
        db.delete(result)

    db.commit()

    return {
        "message": "Madde bazlı karşılaştırma sonuçları başarıyla silindi.",
        "comparison_id": comparison_id,
        "deleted_result_count": deleted_count
    }