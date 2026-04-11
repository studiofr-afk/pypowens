"""Bank account types endpoint."""

from __future__ import annotations

from pypowens.base import BaseEndpoint
from pypowens.data_aggregation.account_types.models import AccountType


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
