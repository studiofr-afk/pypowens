"""Connector (bank/provider) models."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class ConnectorCapability(BaseModel):
    """Connector capability model."""

    name: str
    value: Any


class ConnectorField(BaseModel):
    """Connector authentication field."""

    name: str
    label: str | None = None
    type: str  # e.g., "text", "password", "list"
    required: bool = True
    regex: str | None = None
    values: list[dict[str, Any]] | None = None


class Connector(BaseModel):
    """Bank/Provider connector model.

    Represents a financial institution or service that can be connected.
    """

    id: int
    name: str
    hidden: bool = False
    charged: bool = True
    code: str | None = None
    beta: bool = False
    color: str | None = None
    slug: str | None = None
    uuid: str

    # Capabilities
    capabilities: list[str] | None = None

    # Categories
    categories: list[str] | None = None

    # Authentication fields (when expanded with ?expand=fields)
    fields: list[ConnectorField] | None = None

    # Source information (when expanded with ?expand=sources)
    sources: list[dict[str, Any]] | None = None

    # Sync frequency
    sync_frequency: int | None = Field(default=None, alias="sync_frequency")

    # Months to fetch
    months_to_fetch: int | None = Field(default=None, alias="months_to_fetch")


class ConnectorSource(BaseModel):
    """Connector source (OpenAPI vs DirectAccess)."""

    id: int
    id_connector: int = Field(alias="id_connector")
    name: str
    module: str | None = None
