"""Account ownerships endpoint."""

from __future__ import annotations

from pypowens.base import BaseEndpoint
from pypowens.data_aggregation.account_ownerships.models import AccountOwnership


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
