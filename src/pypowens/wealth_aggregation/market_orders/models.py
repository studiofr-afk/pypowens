"""Market order models for wealth aggregation."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class MarketOrder(BaseModel):
    """Market order model."""

    id: int
    id_account: int = Field(alias="id_account")
    id_security: int | None = Field(default=None, alias="id_security")

    label: str
    code: str | None = None

    date: str  # ISO date format
    direction: str  # "buy" or "sell"
    quantity: float
    unitprice: float
    amount: float

    state: str  # e.g., "executed", "pending"
    validity_date: str | None = Field(default=None, alias="validity_date")

    last_update: datetime | None = Field(default=None, alias="last_update")
