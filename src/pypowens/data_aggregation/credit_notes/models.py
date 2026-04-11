"""Credit note models for data aggregation."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class CreditNoteAmount(BaseModel):
    """Monetary amount with currency for credit notes."""

    value: float
    currency: str | None = None


class CreditNote(BaseModel):
    """Credit note model."""

    id: int
    id_connection: int | None = Field(default=None, alias="id_connection")
    id_account: int | None = Field(default=None, alias="id_account")
    id_user: int | None = Field(default=None, alias="id_user")
    id_invoice: int | None = Field(default=None, alias="id_invoice")

    number: str | None = None
    label: str | None = None
    status: str | None = None
    type: str | None = None
    reason: str | None = None
    date: str | None = None

    total: CreditNoteAmount | None = None
    currency: str | None = None

    last_update: datetime | None = Field(default=None, alias="last_update")
    deleted: datetime | None = None
