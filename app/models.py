"""Pydantic models for chatbot conversations."""

from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, Field


class Message(BaseModel):
    role: str
    content: str
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class Conversation(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    messages: list[Message] = Field(default_factory=list)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )