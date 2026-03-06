"""Wealth aggregation endpoints."""

from __future__ import annotations


from pypowens.endpoints.base import BaseEndpoint
from pypowens.models.wealth import (
    Investment,
    InvestmentHistory,
    LoanAmortization,
    MarketOrder,
    Pocket,
)


class InvestmentsEndpoint(BaseEndpoint):
    """Investments endpoint for wealth aggregation."""

    async def list(
        self,
        auth_token: str,
        *,
        account_id: int | None = None,
        connection_id: int | None = None,
    ) -> list[Investment]:
        """List investments for a user.

        Args:
            auth_token: User's access token
            account_id: Optional account ID to filter by
            connection_id: Optional connection ID to filter by

        Returns:
            List of Investment objects

        Example:
            ```python
            # All investments
            investments = await client.investments.list(token)

            # By account
            investments = await client.investments.list(
                token, account_id=123
            )
            ```
        """
        if account_id:
            path = f"/users/me/accounts/{account_id}/investments"
        elif connection_id:
            path = f"/users/me/connections/{connection_id}/investments"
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
        """Get a single investment by ID.

        Args:
            auth_token: User's access token
            investment_id: Investment ID

        Returns:
            Investment object

        Example:
            ```python
            investment = await client.investments.get(token, 123)
            ```
        """
        response = await self._request(
            "GET",
            f"/investments/{investment_id}",
            auth_token=auth_token,
        )

        return Investment.model_validate(response)

    async def get_history(
        self,
        auth_token: str,
        investment_id: int,
    ) -> list[InvestmentHistory]:
        """Get history of an investment.

        Args:
            auth_token: User's access token
            investment_id: Investment ID

        Returns:
            List of InvestmentHistory objects

        Example:
            ```python
            history = await client.investments.get_history(token, 123)
            ```
        """
        response = await self._request(
            "GET",
            f"/investments/{investment_id}/history",
            auth_token=auth_token,
        )

        history_data = response.get("history", [])
        return [InvestmentHistory.model_validate(h) for h in history_data]


class MarketOrdersEndpoint(BaseEndpoint):
    """Market orders endpoint."""

    async def list(
        self,
        auth_token: str,
        *,
        account_id: int | None = None,
        connection_id: int | None = None,
    ) -> list[MarketOrder]:
        """List market orders for a user.

        Args:
            auth_token: User's access token
            account_id: Optional account ID to filter by
            connection_id: Optional connection ID to filter by

        Returns:
            List of MarketOrder objects

        Example:
            ```python
            orders = await client.market_orders.list(token)
            ```
        """
        if account_id:
            path = f"/users/me/accounts/{account_id}/marketorders"
        elif connection_id:
            path = f"/users/me/connections/{connection_id}/marketorders"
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
        """Get a single market order by ID.

        Args:
            auth_token: User's access token
            market_order_id: Market order ID

        Returns:
            MarketOrder object

        Example:
            ```python
            order = await client.market_orders.get(token, 456)
            ```
        """
        response = await self._request(
            "GET",
            f"/marketorders/{market_order_id}",
            auth_token=auth_token,
        )

        return MarketOrder.model_validate(response)


class PocketsEndpoint(BaseEndpoint):
    """Pockets endpoint (free shares allocation)."""

    async def list(
        self,
        auth_token: str,
        *,
        investment_id: int | None = None,
        account_id: int | None = None,
        connection_id: int | None = None,
    ) -> list[Pocket]:
        """List pockets for a user.

        Args:
            auth_token: User's access token
            investment_id: Optional investment ID to filter by
            account_id: Optional account ID to filter by
            connection_id: Optional connection ID to filter by

        Returns:
            List of Pocket objects

        Example:
            ```python
            pockets = await client.pockets.list(token)
            ```
        """
        if investment_id:
            path = f"/users/me/investments/{investment_id}/pockets"
        elif account_id:
            path = f"/users/me/accounts/{account_id}/pockets"
        elif connection_id:
            path = f"/users/me/connections/{connection_id}/pockets"
        else:
            path = "/users/me/pockets"

        response = await self._request(
            "GET",
            path,
            auth_token=auth_token,
        )

        pockets_data = response.get("pockets", [])
        return [Pocket.model_validate(p) for p in pockets_data]

    async def get(
        self,
        auth_token: str,
        pocket_id: int,
    ) -> Pocket:
        """Get a single pocket by ID.

        Args:
            auth_token: User's access token
            pocket_id: Pocket ID

        Returns:
            Pocket object

        Example:
            ```python
            pocket = await client.pockets.get(token, 789)
            ```
        """
        response = await self._request(
            "GET",
            f"/pockets/{pocket_id}",
            auth_token=auth_token,
        )

        return Pocket.model_validate(response)


class LoanAmortizationsEndpoint(BaseEndpoint):
    """Loan amortizations endpoint."""

    async def list(
        self,
        auth_token: str,
        *,
        account_id: int | None = None,
        connection_id: int | None = None,
    ) -> list[LoanAmortization]:
        """List loan amortizations for a user.

        Args:
            auth_token: User's access token
            account_id: Optional account ID to filter by
            connection_id: Optional connection ID to filter by

        Returns:
            List of LoanAmortization objects

        Example:
            ```python
            amortizations = await client.loan_amortizations.list(token)
            ```
        """
        if account_id:
            path = f"/users/me/accounts/{account_id}/amortizations"
        elif connection_id:
            path = f"/users/me/connections/{connection_id}/amortizations"
        else:
            path = "/users/me/amortizations"

        response = await self._request(
            "GET",
            path,
            auth_token=auth_token,
        )

        amortizations_data = response.get("amortizations", [])
        return [LoanAmortization.model_validate(a) for a in amortizations_data]
