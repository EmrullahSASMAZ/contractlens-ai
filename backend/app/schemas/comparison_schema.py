from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ComparisonCreateRequest(BaseModel):
    contract_a_id: int
    contract_b_id: int


class ComparisonResponse(BaseModel):
    id: int
    contract_a_id: int
    contract_b_id: int
    similarity_score: float
    common_word_count: int
    different_word_count: int
    summary: str | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ComparisonCreateResponse(BaseModel):
    message: str
    comparison: ComparisonResponse


class ComparisonListResponse(BaseModel):
    id: int
    contract_a_id: int
    contract_b_id: int
    similarity_score: float
    summary: str | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ComparisonDeleteResponse(BaseModel):
    message: str
    comparison_id: int