"""Investment models for wealth aggregation."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class Investment(BaseModel):
    """Investment model for wealth aggregation."""

    id: int
    id_account: int = Field(alias="id_account")
    id_security: int | None = Field(default=None, alias="id_security")

    label: str
    code: str | None = None
    code_type: str | None = Field(default=None, alias="code_type")

    quantity: float
    unitprice: float | None = None
    unitvalue: float | None = None
    valuation: float

    diff: float | None = None
    diff_percent: float | None = Field(default=None, alias="diff_percent")

    portfolio_share: float | None = Field(default=None, alias="portfolio_share")

    description: str | None = None
    last_update: datetime | None = Field(default=None, alias="last_update")

    # Vesting information
    vdate: str | None = None  # ISO date
    pru: float | None = None


class InvestmentHistory(BaseModel):
    """Investment history value model."""

    id_investment: int = Field(alias="id_investment")
    date: str  # ISO date format
    unitvalue: float
    valuation: float
