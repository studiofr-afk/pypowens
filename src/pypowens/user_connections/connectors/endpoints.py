"""Connectors endpoint for bank/provider information."""

from __future__ import annotations

from typing import Any

from pypowens.base import BaseEndpoint
from pypowens.user_connections.connectors.models import Connector


class ConnectorsEndpoint(BaseEndpoint):
    """Connectors endpoint for managing bank and service provider information."""

    async def list(
        self,
        *,
        expand: str | list[str] | None = None,
        capability: str | None = None,
    ) -> list[Connector]:
        """List all available connectors (banks/providers).

        Args:
            expand: Fields to expand (e.g., 'fields', 'sources')
            capability: Filter by capability (e.g., 'bank', 'document')

        Returns:
            List of Connector objects

        Example:
            ```python
            # Get all connectors with authentication fields
            connectors = await client.connectors.list(expand='fields')

            # Get only bank connectors
            banks = await client.connectors.list(capability='bank')
            ```
        """
        params: dict[str, Any] = {}

        if expand:
            if isinstance(expand, list):
                params["expand"] = ",".join(expand)
            else:
                params["expand"] = expand

        if capability:
            params["capability"] = capability

        response = await self._request("GET", "/connectors", params=params)

        # Response is a dict with 'connectors' key
        connectors_data = response.get("connectors", [])
        return [Connector.model_validate(c) for c in connectors_data]

    async def get(
        self,
        connector_id: int,
        *,
        expand: str | list[str] | None = None,
    ) -> Connector:
        """Get details of a specific connector.

        Args:
            connector_id: ID of the connector
            expand: Fields to expand (e.g., 'fields', 'sources')

        Returns:
            Connector object

        Example:
            ```python
            # Get connector with authentication fields
            connector = await client.connectors.get(40, expand='fields')
            ```
        """
        params: dict[str, Any] = {}

        if expand:
            if isinstance(expand, list):
                params["expand"] = ",".join(expand)
            else:
                params["expand"] = expand

        response = await self._request(
            "GET",
            f"/connectors/{connector_id}",
            params=params,
        )

        return Connector.model_validate(response)

    async def search(self, query: str) -> list[Connector]:
        """Search for connectors by name.

        Args:
            query: Search query

        Returns:
            List of matching Connector objects

        Example:
            ```python
            results = await client.connectors.search("Crédit")
            ```
        """
        params = {"search": query}

        response = await self._request("GET", "/connectors", params=params)

        connectors_data = response.get("connectors", [])
        return [Connector.model_validate(c) for c in connectors_data]
