"""Utility functions for PyPowens."""

from __future__ import annotations

from typing import Any


def clean_none_values(data: dict[str, Any]) -> dict[str, Any]:
    """Remove None values from a dictionary.

    Args:
        data: Dictionary to clean

    Returns:
        Dictionary with None values removed
    """
    return {k: v for k, v in data.items() if v is not None}


def build_url(base_url: str, path: str, **params: Any) -> str:
    """Build a URL with query parameters.

    Args:
        base_url: Base URL
        path: Path to append
        **params: Query parameters

    Returns:
        Full URL with query parameters
    """
    url = f"{base_url}{path}"
    clean_params = clean_none_values(params)

    if clean_params:
        query_string = "&".join(f"{k}={v}" for k, v in clean_params.items())
        url = f"{url}?{query_string}"

    return url
