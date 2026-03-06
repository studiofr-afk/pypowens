"""Accounts endpoint for managing bank accounts."""

from __future__ import annotations

from typing import Any

from pypowens.endpoints.base import BaseEndpoint
from pypowens.models.account import Account


class AccountsEndpoint(BaseEndpoint):
    """Accounts endpoint for managing user's bank accounts."""

    async def list(
        self,
        auth_token: str,
        *,
        all: bool = False,
    ) -> list[Account]:
        """List all user accounts.

        Args:
            auth_token: User's access token
            all: Include deleted/disabled accounts

        Returns:
            List of Account objects

        Example:
            ```python
            accounts = await client.accounts.list(token)
            all_accounts = await client.accounts.list(token, all=True)
            ```
        """
        params: dict[str, Any] = {}
        if all:
            params["all"] = "1"

        response = await self._request(
            "GET",
            "/users/me/accounts",
            params=params,
            auth_token=auth_token,
        )

        accounts_data = response.get("accounts", [])
        return [Account.model_validate(a) for a in accounts_data]

    async def get(
        self,
        auth_token: str,
        account_id: int,
    ) -> Account:
        """Get details of a specific account.

        Args:
            auth_token: User's access token
            account_id: ID of the account

        Returns:
            Account object

        Example:
            ```python
            account = await client.accounts.get(token, 123)
            ```
        """
        response = await self._request(
            "GET",
            f"/accounts/{account_id}",
            auth_token=auth_token,
        )

        return Account.model_validate(response)

    async def list_by_connection(
        self,
        auth_token: str,
        connection_id: int,
        *,
        all: bool = False,
    ) -> list[Account]:
        """List accounts for a specific connection.

        Args:
            auth_token: User's access token
            connection_id: ID of the connection
            all: Include deleted/disabled accounts

        Returns:
            List of Account objects

        Example:
            ```python
            accounts = await client.accounts.list_by_connection(token, 456)
            ```
        """
        params: dict[str, Any] = {}
        if all:
            params["all"] = "1"

        response = await self._request(
            "GET",
            f"/users/me/connections/{connection_id}/accounts",
            params=params,
            auth_token=auth_token,
        )

        accounts_data = response.get("accounts", [])
        return [Account.model_validate(a) for a in accounts_data]

    async def update(
        self,
        auth_token: str,
        account_id: int,
        *,
        name: str | None = None,
        disabled: bool | None = None,
        **other_fields: Any,
    ) -> Account:
        """Update account settings.

        Args:
            auth_token: User's access token
            account_id: ID of the account
            name: New account name
            disabled: Enable/disable account
            **other_fields: Additional fields to update

        Returns:
            Updated Account object

        Example:
            ```python
            # Rename account
            account = await client.accounts.update(
                token,
                123,
                name="My Savings"
            )

            # Disable account
            account = await client.accounts.update(
                token,
                123,
                disabled=True
            )
            ```
        """
        data: dict[str, Any] = {}

        if name is not None:
            data["name"] = name
        if disabled is not None:
            data["disabled"] = disabled

        data.update(other_fields)

        response = await self._request(
            "PATCH",
            f"/accounts/{account_id}",
            json=data,
            auth_token=auth_token,
        )

        return Account.model_validate(response)

    async def delete(
        self,
        auth_token: str,
        account_id: int,
    ) -> dict[str, Any]:
        """Delete an account.

        Args:
            auth_token: User's access token
            account_id: ID of the account to delete

        Returns:
            Response data

        Example:
            ```python
            await client.accounts.delete(token, 123)
            ```
        """
        return await self._request(
            "DELETE",
            f"/accounts/{account_id}",
            auth_token=auth_token,
        )
