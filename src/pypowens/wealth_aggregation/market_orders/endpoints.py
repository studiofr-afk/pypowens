"""Market orders endpoint for wealth aggregation."""

from __future__ import annotations

from pypowens.base import BaseEndpoint
from pypowens.wealth_aggregation.market_orders.models import MarketOrder


class MarketOrdersEndpoint(BaseEndpoint):
    """Market orders endpoint for wealth aggregation."""

    async def list(
        self,
        auth_token: str,
        *,
        account_id: int | None = None,
    ) -> list[MarketOrder]:
        """List user market orders.

        Args:
            auth_token: User's access token
            account_id: Optional account ID filter

        Returns:
            List of MarketOrder objects

        Example:
            ```python
            orders = await client.market_orders.list(token)
            ```
        """
        if account_id:
            path = f"/users/me/accounts/{account_id}/marketorders"
        else:
            path = "/users/me/marketorders"

        response = await self._request(
            "GET",
            path,
            auth_token=auth_token,
        )

        orders_data = response.get("marketorders", [])
        return [MarketOrder.model_validate(o) for o in orders_data]

    async def get(
        self,
        auth_token: str,
        market_order_id: int,
    ) -> MarketOrder:
        """Get a specific market order.

        Args:
            auth_token: User's access token
            market_order_id: Market order ID

        Returns:
            MarketOrder object

        Example:
            ```python
            order = await client.market_orders.get(token, 789)
            ```
        """
        response = await self._request(
            "GET",
            f"/marketorders/{market_order_id}",
            auth_token=auth_token,
        )

        return MarketOrder.model_validate(response)
