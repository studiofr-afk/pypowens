"""Bank account models."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field

from pypowens.data_aggregation.currencies.models import Currency


class Account(BaseModel):
    """Bank account model.

    Represents a bank account with balance and transaction information.
    """

    id: int
    id_connection: int = Field(alias="id_connection")
    id_user: int | None = Field(default=None, alias="id_user")
    id_source: int | None = Field(default=None, alias="id_source")
    id_parent: int | None = Field(default=None, alias="id_parent")

    # Account details
    number: str | None = None
    original_name: str
    name: str
    balance: float
    coming: float | None = None
    currency: Currency
    display: bool = True

    # Account type
    type: str  # e.g., "checking", "savings", "card", "loan", etc.

    # IBAN
    iban: str | None = None
    bic: str | None = None

    # Timestamps
    last_update: datetime | None = Field(default=None, alias="last_update")
    deleted: datetime | None = None
    disabled: datetime | None = None

    # Bookmarked
    bookmarked: int = 0

    # Additional metadata
    error: str | None = None
    usage: str | None = None
