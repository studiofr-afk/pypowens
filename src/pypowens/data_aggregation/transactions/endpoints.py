"""Transactions endpoint for managing transactions."""

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from pypowens.base import BaseEndpoint
from pypowens.data_aggregation.transactions.models import Transaction


class TransactionsEndpoint(BaseEndpoint):
    """Transactions endpoint for managing bank transactions."""

    async def list(
        self,
        auth_token: str,
        *,
        limit: int = 100,
        offset: int = 0,
        min_date: str | None = None,
        max_date: str | None = None,
        account_id: int | None = None,
        expand: str | list[str] | None = None,
    ) -> list[Transaction]:
        """List transactions with optional filters.

        Args:
            auth_token: User's access token
            limit: Maximum number of transactions to return
            offset: Offset for pagination
            min_date: Minimum transaction date (ISO format: YYYY-MM-DD)
            max_date: Maximum transaction date (ISO format: YYYY-MM-DD)
            account_id: Filter by account ID
            expand: Expand related resources (e.g., 'attachments', 'categories',
                or a list like ['attachments', 'categories'])

        Returns:
            List of Transaction objects

        Example:
            ```python
            # Get latest 50 transactions
            transactions = await client.transactions.list(token, limit=50)

            # Get transactions for date range
            transactions = await client.transactions.list(
                token,
                min_date="2024-01-01",
                max_date="2024-12-31"
            )

            # Get transactions with attachments
            transactions = await client.transactions.list(
                token, expand='attachments'
            )
            ```
        """
        params: dict[str, Any] = {
            "limit": limit,
            "offset": offset,
        }

        if min_date:
            params["min_date"] = min_date
        if max_date:
            params["max_date"] = max_date
        if expand:
            if isinstance(expand, list):
                params["expand"] = ",".join(expand)
            else:
                params["expand"] = expand

        path = "/users/me/transactions"
        if account_id:
            path = f"/users/me/accounts/{account_id}/transactions"

        response = await self._request(
            "GET",
            path,
            params=params,
            auth_token=auth_token,
        )

        transactions_data = response.get("transactions", [])
        return [Transaction.model_validate(t) for t in transactions_data]

    async def get(
        self,
        auth_token: str,
        transaction_id: int,
    ) -> Transaction:
        """Get details of a specific transaction.

        Args:
            auth_token: User's access token
            transaction_id: ID of the transaction

        Returns:
            Transaction object

        Example:
            ```python
            transaction = await client.transactions.get(token, 123456)
            ```
        """
        response = await self._request(
            "GET",
            f"/transactions/{transaction_id}",
            auth_token=auth_token,
        )

        return Transaction.model_validate(response)

    async def list_by_account(
        self,
        auth_token: str,
        account_id: int,
        *,
        limit: int = 100,
        offset: int = 0,
        min_date: str | None = None,
        max_date: str | None = None,
        expand: str | list[str] | None = None,
    ) -> list[Transaction]:
        """List transactions for a specific account.

        Args:
            auth_token: User's access token
            account_id: ID of the account
            limit: Maximum number of transactions
            offset: Offset for pagination
            min_date: Minimum transaction date
            max_date: Maximum transaction date
            expand: Expand related resources (e.g., 'attachments', 'categories')

        Returns:
            List of Transaction objects

        Example:
            ```python
            transactions = await client.transactions.list_by_account(
                token,
                123,
                limit=100
            )
            ```
        """
        return await self.list(
            auth_token,
            account_id=account_id,
            limit=limit,
            offset=offset,
            min_date=min_date,
            max_date=max_date,
            expand=expand,
        )

    async def paginate(
        self,
        auth_token: str,
        *,
        limit: int = 100,
        min_date: str | None = None,
        max_date: str | None = None,
        account_id: int | None = None,
    ) -> AsyncIterator[Transaction]:
        """Paginate through all transactions using an async generator.

        This method automatically handles pagination by fetching transactions
        in batches and yielding them one by one.

        Args:
            auth_token: User's access token
            limit: Batch size for each request
            min_date: Minimum transaction date
            max_date: Maximum transaction date
            account_id: Filter by account ID

        Yields:
            Transaction objects

        Example:
            ```python
            async for transaction in client.transactions.paginate(token):
                print(f"{transaction.date}: {transaction.wording}")
            ```
        """
        offset = 0

        while True:
            transactions = await self.list(
                auth_token,
                limit=limit,
                offset=offset,
                min_date=min_date,
                max_date=max_date,
                account_id=account_id,
            )

            if not transactions:
                break

            for transaction in transactions:
                yield transaction

            # If we got fewer transactions than the limit, we've reached the end
            if len(transactions) < limit:
                break

            offset += limit

    async def update(
        self,
        auth_token: str,
        transaction_id: int,
        **fields: Any,
    ) -> Transaction:
        """Update transaction fields.

        Args:
            auth_token: User's access token
            transaction_id: ID of the transaction
            **fields: Fields to update (e.g., comment, id_category)

        Returns:
            Updated Transaction object

        Example:
            ```python
            transaction = await client.transactions.update(
                token,
                123456,
                comment="Personal expense"
            )
            ```
        """
        response = await self._request(
            "POST",
            f"/users/me/transactions/{transaction_id}",
            json=fields,
            auth_token=auth_token,
        )

        return Transaction.model_validate(response)
