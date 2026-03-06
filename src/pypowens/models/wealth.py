"""Wealth aggregation models."""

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


class LoanAmortization(BaseModel):
    """Loan amortization model."""

    id: int
    id_account: int = Field(alias="id_account")

    date: str  # ISO date format
    debit: float
    capital: float | None = None
    interest: float | None = None
    insurance: float | None = None
    principal_remaining: float | None = Field(default=None, alias="principal_remaining")
