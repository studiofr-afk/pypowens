"""Bank account type model."""

from __future__ import annotations

from pydantic import BaseModel, Field


class AccountType(BaseModel):
    """Bank account type model."""

    id: int
    name: str
    color: str | None = None
    is_invest: bool = Field(default=False, alias="is_invest")
