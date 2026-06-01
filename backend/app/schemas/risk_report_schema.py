from typing import Optional

from pydantic import BaseModel


class RiskReportItem(BaseModel):
    result_id: int

    clause_a_id: Optional[int] = None
    clause_b_id: Optional[int] = None

    clause_a_number: Optional[str] = None
    clause_a_title: Optional[str] = None
    clause_a_preview: Optional[str] = None

    clause_b_number: Optional[str] = None
    clause_b_title: Optional[str] = None
    clause_b_preview: Optional[str] = None

    similarity_score: float
    match_status: str
    risk_level: str
    difference_summary: Optional[str] = None


class RiskReportResponse(BaseModel):
    comparison_id: int

    contract_a_id: int
    contract_b_id: int

    overall_similarity_score: float
    overall_risk_level: str

    total_result_count: int
    high_risk_count: int
    medium_risk_count: int
    low_risk_count: int

    missing_clause_count: int
    extra_clause_count: int
    changed_clause_count: int
    matched_clause_count: int

    executive_summary: str
    recommendations: list[str]

    high_risk_items: list[RiskReportItem]
    missing_items: list[RiskReportItem]
    extra_items: list[RiskReportItem]
    changed_items: list[RiskReportItem]