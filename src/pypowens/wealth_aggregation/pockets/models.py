"""Pocket models for wealth aggregation."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class Pocket(BaseModel):
    """Pocket model (free shares allocation)."""

    id: int
    id_investment: int = Field(alias="id_investment")
    id_account: int | None = Field(default=None, alias="id_account")

    label: str
    quantity: float
    valuation: float

    availability_date: str | None = Field(default=None, alias="availability_date")

    condition: str | None = None
    description: str | None = None

    last_update: datetime | None = Field(default=None, alias="last_update")
