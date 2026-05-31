from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ClauseResponse(BaseModel):
    id: int
    contract_id: int
    clause_number: Optional[str] = None
    title: Optional[str] = None
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ClauseListResponse(BaseModel):
    id: int
    contract_id: int
    clause_number: Optional[str] = None
    title: Optional[str] = None
    content_preview: str
    created_at: datetime


class ClauseSplitResponse(BaseModel):
    message: str
    contract_id: int
    total_clauses: int
    clauses: list[ClauseResponse]


class ClauseDeleteResponse(BaseModel):
    message: str
    contract_id: int
    deleted_clause_count: int