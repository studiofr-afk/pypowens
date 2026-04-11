"""Connections endpoint for managing bank connections."""

from __future__ import annotations

from typing import Any

from pypowens.base import BaseEndpoint
from pypowens.user_connections.connections.models import Connection


class ConnectionsEndpoint(BaseEndpoint):
    """Connections endpoint for managing user's bank connections."""

    async def list(
        self,
        auth_token: str,
        *,
        expand: str | list[str] | None = None,
    ) -> list[Connection]:
        """List all user connections.

        Args:
            auth_token: User's access token
            expand: Fields to expand (e.g., 'connector', 'accounts')

        Returns:
            List of Connection objects

        Example:
            ```python
            connections = await client.connections.list(
                token,
                expand=['connector', 'accounts']
            )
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
            "/users/me/connections",
            params=params,
            auth_token=auth_token,
        )

        connections_data = response.get("connections", [])
        return [Connection.model_validate(c) for c in connections_data]

    async def get(
        self,
        auth_token: str,
        connection_id: int,
        *,
        expand: str | list[str] | None = None,
    ) -> Connection:
        """Get details of a specific connection.

        Args:
            auth_token: User's access token
            connection_id: ID of the connection
            expand: Fields to expand

        Returns:
            Connection object

        Example:
            ```python
            connection = await client.connections.get(token, 123)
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
            f"/users/me/connections/{connection_id}",
            params=params,
            auth_token=auth_token,
        )

        return Connection.model_validate(response)

    async def delete(
        self,
        auth_token: str,
        connection_id: int,
    ) -> dict[str, Any]:
        """Delete a connection.

        Args:
            auth_token: User's access token
            connection_id: ID of the connection to delete

        Returns:
            Response data

        Example:
            ```python
            await client.connections.delete(token, 123)
            ```
        """
        return await self._request(
            "DELETE",
            f"/users/me/connections/{connection_id}",
            auth_token=auth_token,
        )

    async def update(
        self,
        auth_token: str,
        connection_id: int,
        **fields: Any,
    ) -> Connection:
        """Update connection credentials.

        Args:
            auth_token: User's access token
            connection_id: ID of the connection
            **fields: Field values to update

        Returns:
            Updated Connection object

        Example:
            ```python
            connection = await client.connections.update(
                token,
                123,
                password="new_password"
            )
            ```
        """
        response = await self._request(
            "PUT",
            f"/users/me/connections/{connection_id}",
            json=fields,
            auth_token=auth_token,
        )

        return Connection.model_validate(response)
