"""Transaction attachment model."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class TransactionAttachment(BaseModel):
    """Transaction attachment model."""

    id: int
    id_transaction: int = Field(alias="id_transaction")
    file_url: str = Field(alias="file_url")
    file_name: str | None = Field(default=None, alias="file_name")
    file_size: int | None = Field(default=None, alias="file_size")
    file_content_type: str | None = Field(default=None, alias="file_content_type")
    timestamp: datetime
