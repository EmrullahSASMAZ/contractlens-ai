from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ContractBase(BaseModel):
    title: str


class ContractResponse(BaseModel):
    id: int
    title: str
    original_filename: str
    stored_filename: str
    file_path: str
    file_type: str
    raw_text: Optional[str] = None
    cleaned_text: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ContractListResponse(BaseModel):
    id: int
    title: str
    original_filename: str
    file_type: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ContractUploadResponse(BaseModel):
    message: str
    contract: ContractResponse


class ContractDeleteResponse(BaseModel):
    message: str
    contract_id: int


class ContractTextExtractionResponse(BaseModel):
    message: str
    contract_id: int
    raw_text_length: int
    cleaned_text_length: int
    preview: Optional[str] = None