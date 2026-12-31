from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ChatResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str
    workspace_id: UUID
    created_at: datetime


class ChatUpdate(BaseModel):

    title: str = Field(min_length=1, max_length=255)

    @field_validator("title")
    @classmethod
    def clean(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("title must not be empty")
        return value


class AskRequest(BaseModel):

    workspace_id: UUID
    question: str = Field(min_length=1, max_length=4000)
    chat_id: UUID | None = None
