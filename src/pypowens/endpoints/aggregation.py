"""Additional data aggregation endpoints."""

from __future__ import annotations

from typing import Any

from pypowens.endpoints.base import BaseEndpoint
from pypowens.models.account import Currency
from pypowens.models.aggregation import (
    AccountOwnership,
    AccountType,
    Balance,
    Category,
    TransactionAttachment,
)


class AccountTypesEndpoint(BaseEndpoint):
    """Account types endpoint."""

    async def list(self) -> list[AccountType]:
        """List all bank account types.

        No authentication required.

        Returns:
            List of AccountType objects

        Example:
            ```python
            types = await client.account_types.list()
            ```
        """
        response = await self._request("GET", "/account_types")

        types_data = response.get("account_types", [])
        return [AccountType.model_validate(t) for t in types_data]

    async def get(self, type_id: int) -> AccountType:
        """Get a single account type by ID.

        No authentication required.

        Args:
            type_id: Account type ID

        Returns:
            AccountType object

        Example:
            ```python
            account_type = await client.account_types.get(1)
            ```
        """
        response = await self._request("GET", f"/account_types/{type_id}")

        return AccountType.model_validate(response)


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


class CategoriesEndpoint(BaseEndpoint):
    """Categories endpoint for transaction categorization."""

    async def list(self, auth_token: str) -> list[Category]:
        """List categories (requires categorization feature).

        Args:
            auth_token: User's access token

        Returns:
            List of Category objects

        Example:
            ```python
            categories = await client.categories.list(token)
            ```
        """
        response = await self._request(
            "GET",
            "/users/me/categories",
            auth_token=auth_token,
        )

        categories_data = response.get("categories", [])
        return [Category.model_validate(c) for c in categories_data]


class AttachmentsEndpoint(BaseEndpoint):
    """Transaction attachments endpoint."""

    async def list(
        self,
        auth_token: str,
        transaction_id: int,
    ) -> list[TransactionAttachment]:
        """List attachments for a transaction (requires attachments feature).

        Args:
            auth_token: User's access token
            transaction_id: Transaction ID

        Returns:
            List of TransactionAttachment objects

        Example:
            ```python
            attachments = await client.attachments.list(token, txn_id)
            ```
        """
        response = await self._request(
            "GET",
            f"/users/me/transactions/{transaction_id}/attachments",
            auth_token=auth_token,
        )

        attachments_data = response.get("attachments", [])
        return [TransactionAttachment.model_validate(a) for a in attachments_data]


class AccountOwnershipsEndpoint(BaseEndpoint):
    """Account ownerships endpoint (requires Check feature)."""

    async def list(
        self,
        auth_token: str,
    ) -> list[AccountOwnership]:
        """List account ownerships for a user (requires Check feature).

        Args:
            auth_token: User's access token

        Returns:
            List of AccountOwnership objects

        Example:
            ```python
            ownerships = await client.account_ownerships.list(token)
            ```
        """
        response = await self._request(
            "GET",
            "/users/me/account_ownerships",
            auth_token=auth_token,
        )

        ownerships_data = response.get("account_ownerships", [])
        return [AccountOwnership.model_validate(o) for o in ownerships_data]
