"""Transaction models."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class Transaction(BaseModel):
    """Transaction model.

    Represents a bank transaction with details about date, amount, and categorization.
    """

    id: int
    id_account: int = Field(alias="id_account")
    id_user: int | None = Field(default=None, alias="id_user")
    id_category: int | None = Field(default=None, alias="id_category")

    # Transaction details
    webid: str | None = None
    application_date: str | None = Field(default=None, alias="application_date")
    date: str  # ISO date format
    rdate: str | None = None  # Real date
    value: float
    gross_value: float | None = Field(default=None, alias="gross_value")
    original_value: float | None = Field(default=None, alias="original_value")

    # Description
    wording: str
    original_wording: str | None = Field(default=None, alias="original_wording")
    simplified_wording: str | None = Field(default=None, alias="simplified_wording")

    # Transaction type
    type: str  # e.g., "deferred_card", "card", "check", "transfer", etc.
    state: str  # e.g., "new", "parsed", "categorized"

    # Additional info
    coming: bool = False
    active: bool = True
    comment: str | None = None

    # Card info
    id_card: int | None = Field(default=None, alias="id_card")
    card: str | None = None

    # Timestamps
    last_update: datetime | None = Field(default=None, alias="last_update")
    deleted: datetime | None = None

    # Commission
    commission: float | None = None
    commission_currency: str | None = Field(default=None, alias="commission_currency")

    # Country
    country: str | None = None
    counterparty: str | None = None

    # Metadata
    original_currency: dict[str, Any] | None = Field(default=None, alias="original_currency")
    natures: list[str] | None = None


class TransactionCluster(BaseModel):
    """Transaction cluster for grouped transactions."""

    id: int
    id_account: int = Field(alias="id_account")
    mean_amount: float = Field(alias="mean_amount")
    wording: str
    next_date: str | None = Field(default=None, alias="next_date")
    transactions_count: int = Field(alias="transactions_count")
    enabled: bool = True
