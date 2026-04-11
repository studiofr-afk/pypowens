"""Account balance model."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Balance(BaseModel):
    """Account balance for a specific date."""

    id_account: int = Field(alias="id_account")
    date: str  # ISO date format
    balance: float
    income: float | None = None
    outcome: float | None = None
