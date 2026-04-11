"""Loan amortization models for wealth aggregation."""

from __future__ import annotations

from pydantic import BaseModel, Field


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
