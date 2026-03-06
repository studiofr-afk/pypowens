"""Additional data aggregation models."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class AccountType(BaseModel):
    """Bank account type model."""

    id: int
    name: str
    color: str | None = None
    is_invest: bool = Field(default=False, alias="is_invest")


class Balance(BaseModel):
    """Account balance for a specific date."""

    id_account: int = Field(alias="id_account")
    date: str  # ISO date format
    balance: float
    income: float | None = None
    outcome: float | None = None


class Category(BaseModel):
    """Transaction category model."""

    id: int
    id_parent_category: int | None = Field(default=None, alias="id_parent_category")
    name: str
    name_displayed: str | None = Field(default=None, alias="name_displayed")
    color: str | None = None
    income: bool = False
    refundable: bool = False


class TransactionAttachment(BaseModel):
    """Transaction attachment model."""

    id: int
    id_transaction: int = Field(alias="id_transaction")
    file_url: str = Field(alias="file_url")
    file_name: str | None = Field(default=None, alias="file_name")
    file_size: int | None = Field(default=None, alias="file_size")
    file_content_type: str | None = Field(default=None, alias="file_content_type")
    timestamp: datetime


class AccountOwnership(BaseModel):
    """Account ownership model (requires Check feature)."""

    id: int
    id_account: int = Field(alias="id_account")
    ownership: float  # Percentage of ownership
    role: str | None = None
