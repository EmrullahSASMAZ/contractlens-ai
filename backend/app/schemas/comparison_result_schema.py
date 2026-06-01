from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ComparisonResultResponse(BaseModel):
    id: int
    comparison_id: int

    clause_a_id: Optional[int] = None
    clause_b_id: Optional[int] = None

    similarity_score: float
    match_status: str
    risk_level: str
    difference_summary: Optional[str] = None

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ComparisonResultDetailResponse(BaseModel):
    id: int
    comparison_id: int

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

    created_at: datetime


class ClauseAnalysisCreateResponse(BaseModel):
    message: str
    comparison_id: int
    total_results: int
    high_risk_count: int
    medium_risk_count: int
    low_risk_count: int
    results: list[ComparisonResultResponse]


class ComparisonResultDeleteResponse(BaseModel):
    message: str
    comparison_id: int
    deleted_result_count: int