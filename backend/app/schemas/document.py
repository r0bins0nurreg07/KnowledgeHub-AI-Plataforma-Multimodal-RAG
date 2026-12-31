from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models.document import DocumentStatus


class DocumentResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    filename: str
    extension: str
    mime_type: str
    file_size: int
    status: DocumentStatus
    workspace_id: UUID
    uploaded_by: UUID
    created_at: datetime


class DocumentUpdate(BaseModel):

    filename: str = Field(min_length=1, max_length=255)

    @field_validator("filename")
    @classmethod
    def clean(cls, value: str) -> str:
        value = value.strip()
        if not value or "/" in value or "\\" in value:
            raise ValueError("invalid filename")
        return value


class DocumentUploadResponse(DocumentResponse):

    chunks_extracted: int
