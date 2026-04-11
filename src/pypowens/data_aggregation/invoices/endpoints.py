"""Invoices endpoint for data aggregation."""

from __future__ import annotations

from typing import Any

from pypowens.base import BaseEndpoint
from pypowens.data_aggregation.invoices.models import Invoice


class InvoicesEndpoint(BaseEndpoint):
    """Invoices endpoint for retrieving user invoices."""

    async def list(
        self,
        auth_token: str,
        *,
        connection_id: int | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[Invoice]:
        """List invoices for a user.

        Args:
            auth_token: User's access token
            connection_id: Optional connection ID to filter by
            limit: Maximum number of invoices to return
            offset: Offset for pagination

        Returns:
            List of Invoice objects

        Example:
            ```python
            invoices = await client.invoices.list(token)

            # By connection
            invoices = await client.invoices.list(
                token, connection_id=456
            )
            ```
        """
        if connection_id:
            path = f"/users/me/connections/{connection_id}/invoices"
        else:
            path = "/users/me/invoices"

        params: dict[str, Any] = {}
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        response = await self._request(
            "GET",
            path,
            params=params,
            auth_token=auth_token,
        )

        invoices_data = response.get("invoices", [])
        return [Invoice.model_validate(i) for i in invoices_data]

    async def get(
        self,
        auth_token: str,
        invoice_id: int,
    ) -> Invoice:
        """Get a single invoice by ID.

        Args:
            auth_token: User's access token
            invoice_id: Invoice ID

        Returns:
            Invoice object

        Example:
            ```python
            invoice = await client.invoices.get(token, 123)
            ```
        """
        response = await self._request(
            "GET",
            f"/users/me/invoices/{invoice_id}",
            auth_token=auth_token,
        )

        return Invoice.model_validate(response)
