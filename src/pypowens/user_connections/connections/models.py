"""Connection models."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class ConnectionState(BaseModel):
    """Connection state information."""

    error: str | None = None
    error_message: str | None = Field(default=None, alias="error_message")
    code: str | None = None


class Connection(BaseModel):
    """Bank connection model.

    Represents a connection to a financial institution with authentication status.
    """

    id: int
    id_user: int = Field(alias="id_user")
    id_connector: int = Field(alias="id_connector")
    id_source: int | None = Field(default=None, alias="id_source")

    # Connection state
    state: str | None = None  # e.g., "valid", "SCARequired", "passwordExpired"
    active: bool = True

    # Timestamps
    last_update: datetime | None = Field(default=None, alias="last_update")
    created: datetime | None = None
    next_try: datetime | None = Field(default=None, alias="next_try")

    # Error information
    error: str | None = None
    error_message: str | None = Field(default=None, alias="error_message")
    expire: datetime | None = None

    # Additional fields
    fields: dict[str, Any] | None = None

    # Connector info (when expanded)
    connector: Any | None = None  # Would be Connector model

    # Accounts (when expanded)
    accounts: list[Any] | None = None  # Would be list of Account models


class ConnectionLog(BaseModel):
    """Connection synchronization log."""

    id: int
    id_user: int = Field(alias="id_user")
    id_connection: int = Field(alias="id_connection")
    id_connector: int = Field(alias="id_connector")
    id_source: int | None = Field(default=None, alias="id_source")

    timestamp: datetime
    start: datetime
    statut: int
    error: str | None = None
    error_message: str | None = Field(default=None, alias="error_message")

    next_try: datetime | None = Field(default=None, alias="next_try")
