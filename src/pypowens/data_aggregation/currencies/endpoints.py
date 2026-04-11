"""Currencies endpoint."""

from __future__ import annotations

from pypowens.base import BaseEndpoint
from pypowens.data_aggregation.currencies.models import Currency


class CurrenciesEndpoint(BaseEndpoint):
    """Currencies endpoint."""

    async def list(self) -> list[Currency]:
        """List all supported currencies.

        No authentication required.

        Returns:
            List of Currency objects

        Example:
            ```python
            currencies = await client.currencies.list()
            ```
        """
        response = await self._request("GET", "/currencies")

        currencies_data = response.get("currencies", [])
        return [Currency.model_validate(c) for c in currencies_data]
