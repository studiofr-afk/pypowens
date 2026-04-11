"""Account ownership model."""

from __future__ import annotations

from pydantic import BaseModel, Field


class AccountOwnership(BaseModel):
    """Account ownership model (requires Check feature)."""

    id: int
    id_account: int = Field(alias="id_account")
    ownership: float  # Percentage of ownership
    role: str | None = None
