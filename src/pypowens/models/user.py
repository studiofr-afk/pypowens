"""User and authentication models."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class User(BaseModel):
    """Powens user model."""

    id: int
    platform: str | None = None
    signin: datetime | None = None

    # Optional fields
    email: str | None = None
    external_id: str | None = None

    # Metadata
    extra: dict[str, Any] | None = Field(default=None, alias="meta")


class UserToken(BaseModel):
    """User authentication token."""

    access_token: str = Field(alias="access_token")
    expires_in: int | None = Field(default=None, alias="expires_in")
    token_type: str = Field(default="Bearer", alias="token_type")

    # User info
    user: User | None = None


class TempCode(BaseModel):
    """Temporary authentication code for webview."""

    code: str
    expires_at: datetime | None = Field(default=None, alias="expires_at")
