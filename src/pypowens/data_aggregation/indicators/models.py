"""Indicator models for data aggregation."""

from __future__ import annotations

from pydantic import BaseModel, Field


class MonetaryAmount(BaseModel):
    """Monetary amount with currency."""

    value: float | None = None
    currency: str | None = None


class GamblingIndicators(BaseModel):
    """Gambling-related indicators."""

    total: MonetaryAmount | None = None
    count: int | None = None


class LoansIndicators(BaseModel):
    """Loan-related indicators."""

    total: MonetaryAmount | None = None
    count: int | None = None


class ReturnDebitIndicators(BaseModel):
    """Return debit indicators."""

    total: MonetaryAmount | None = None
    count: int | None = None


class DetailsIndicators(BaseModel):
    """Detailed breakdown of indicators."""

    income: MonetaryAmount | None = None
    outcome: MonetaryAmount | None = None
    balance: MonetaryAmount | None = None
    savings: MonetaryAmount | None = None
    gambling: GamblingIndicators | None = None
    loans: LoansIndicators | None = None
    return_debit: ReturnDebitIndicators | None = Field(
        default=None, alias="return_debit"
    )


class MonthlyIndicators(BaseModel):
    """Indicators for a specific month."""

    month: str | None = None
    income: MonetaryAmount | None = None
    outcome: MonetaryAmount | None = None
    balance: MonetaryAmount | None = None
    details: DetailsIndicators | None = None


class Indicators(BaseModel):
    """Aggregated indicators over a period."""

    income: MonetaryAmount | None = None
    outcome: MonetaryAmount | None = None
    balance: MonetaryAmount | None = None
    monthly: list[MonthlyIndicators] | None = None
    details: DetailsIndicators | None = None


class UserIndicators(BaseModel):
    """User indicators response model."""

    id_user: int | None = Field(default=None, alias="id_user")
    indicators: Indicators | None = None
