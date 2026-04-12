"""Investments endpoint for wealth aggregation."""

from __future__ import annotations

from typing import Any

from pypowens.base import BaseEndpoint
from pypowens.wealth_aggregation.investments.models import (
    Investment,
    InvestmentHistory,
)


class InvestmentsEndpoint(BaseEndpoint):
    """Investments endpoint for wealth aggregation."""

    async def list(
        self,
        auth_token: str,
        *,
        account_id: int | None = None,
    ) -> list[Investment]:
        """List user investments.

        Args:
            auth_token: User's access token
            account_id: Optional account ID filter

        Returns:
            List of Investment objects

        Example:
            ```python
            investments = await client.investments.list(token)
            # By account
            investments = await client.investments.list(
                token, account_id=123
            )
            ```
        """
        if account_id:
            path = f"/users/me/accounts/{account_id}/investments"
        else:
            path = "/users/me/investments"

        response = await self._request(
            "GET",
            path,
            auth_token=auth_token,
        )

        investments_data = response.get("investments", [])
        return [Investment.model_validate(i) for i in investments_data]

    async def get(
        self,
        auth_token: str,
        investment_id: int,
    ) -> Investment:
        """Get a specific investment.

        Args:
            auth_token: User's access token
            investment_id: Investment ID

        Returns:
            Investment object

        Example:
            ```python
            investment = await client.investments.get(token, 456)
            ```
        """
        response = await self._request(
            "GET",
            f"/users/me/investments/{investment_id}",
            auth_token=auth_token,
        )

        return Investment.model_validate(response)

    async def get_history(
        self,
        auth_token: str,
        investment_id: int,
        *,
        min_date: str | None = None,
        max_date: str | None = None,
    ) -> list[InvestmentHistory]:
        """Get value history for a specific investment.

        Args:
            auth_token: User's access token
            investment_id: Investment ID
            min_date: Start date (ISO format: YYYY-MM-DD)
            max_date: End date (ISO format: YYYY-MM-DD)

        Returns:
            List of InvestmentHistory objects

        Example:
            ```python
            history = await client.investments.get_history(
                token, 456, min_date="2024-01-01"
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
            f"/users/me/investments/{investment_id}/history",
            params=params,
            auth_token=auth_token,
        )

        history_data = response.get("history", [])
        return [InvestmentHistory.model_validate(h) for h in history_data]
