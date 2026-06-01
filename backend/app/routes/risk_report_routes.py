from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.models.comparison_model import Comparison
from app.models.comparison_result_model import ComparisonResult
from app.schemas.risk_report_schema import RiskReportResponse
from app.services.risk_report_service import build_risk_report


router = APIRouter(
    prefix="/comparisons",
    tags=["Risk Report"]
)


@router.get(
    "/{comparison_id}/risk-report",
    response_model=RiskReportResponse
)
def get_risk_report(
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

    if not results:
        raise HTTPException(
            status_code=400,
            detail="Bu karşılaştırma için önce madde bazlı analiz oluşturulmalıdır."
        )

    return build_risk_report(
        comparison=comparison,
        results=results
    )