"""Currency model."""

from __future__ import annotations

from pydantic import BaseModel


class Currency(BaseModel):
    """Currency model."""

    id: str
    symbol: str | None = None
    prefix: bool = False
    crypto: bool = False
    precision: int = 2
