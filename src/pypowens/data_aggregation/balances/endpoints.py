"""Balances endpoint."""

from __future__ import annotations

from typing import Any

from pypowens.base import BaseEndpoint
from pypowens.data_aggregation.balances.models import Balance


class BalancesEndpoint(BaseEndpoint):
    """Balances endpoint."""

    async def get(
        self,
        auth_token: str,
        account_id: int,
        *,
        min_date: str | None = None,
        max_date: str | None = None,
    ) -> list[Balance]:
        """Get balances of an account for a given period.

        Args:
            auth_token: User's access token
            account_id: Account ID
            min_date: Start date (ISO format: YYYY-MM-DD)
            max_date: End date (ISO format: YYYY-MM-DD)

        Returns:
            List of Balance objects

        Example:
            ```python
            balances = await client.balances.get(
                token,
                account_id=123,
                min_date="2024-01-01",
                max_date="2024-01-31"
            )
            ```
        """
        params: dict[str, Any] = {}
        if min_date:
            params["min_date"] = min_date
        if max_date:
            params["max_date"] = max_date

        response = await self._request(
            "GET",
            f"/users/me/accounts/{account_id}/balances",
            params=params,
            auth_token=auth_token,
        )

        balances_data = response.get("balances", [])
        return [Balance.model_validate(b) for b in balances_data]
