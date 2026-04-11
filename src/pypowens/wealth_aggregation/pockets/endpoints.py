"""Pockets endpoint for wealth aggregation."""

from __future__ import annotations

from pypowens.base import BaseEndpoint
from pypowens.wealth_aggregation.pockets.models import Pocket


class PocketsEndpoint(BaseEndpoint):
    """Pockets endpoint for free shares / savings pockets."""

    async def list(
        self,
        auth_token: str,
        *,
        account_id: int | None = None,
    ) -> list[Pocket]:
        """List user pockets (free shares allocations).

        Args:
            auth_token: User's access token
            account_id: Optional account ID filter

        Returns:
            List of Pocket objects

        Example:
            ```python
            pockets = await client.pockets.list(token)
            ```
        """
        path = (
            f"/users/me/accounts/{account_id}/pockets"
            if account_id
            else "/users/me/pockets"
        )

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
        """Get a specific pocket.

        Args:
            auth_token: User's access token
            pocket_id: Pocket ID

        Returns:
            Pocket object

        Example:
            ```python
            pocket = await client.pockets.get(token, 101)
            ```
        """
        response = await self._request(
            "GET",
            f"/pockets/{pocket_id}",
            auth_token=auth_token,
        )

        return Pocket.model_validate(response)
