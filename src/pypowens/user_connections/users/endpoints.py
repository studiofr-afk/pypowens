"""User management endpoint."""

from __future__ import annotations

from pypowens.base import BaseEndpoint
from pypowens.user_connections.users.models import User


class UsersEndpoint(BaseEndpoint):
    """Users endpoint for user management operations."""

    async def list(self, users_token: str) -> list[User]:
        """List all users of the domain.

        Requires a special users token available from the console settings.

        Args:
            users_token: Users management token from console

        Returns:
            List of User objects

        Example:
            ```python
            users = await client.users.list(users_token)
            ```
        """
        response = await self._request(
            "GET",
            "/users",
            auth_token=users_token,
        )

        users_data = response.get("users", [])
        return [User.model_validate(u) for u in users_data]

    async def get(self, user_id: int, users_token: str) -> User:
        """Get a single user by ID.

        Args:
            user_id: ID of the user to retrieve
            users_token: Users management token from console

        Returns:
            User object

        Example:
            ```python
            user = await client.users.get(123, users_token)
            ```
        """
        response = await self._request(
            "GET",
            f"/users/{user_id}",
            auth_token=users_token,
        )

        return User.model_validate(response)

    async def delete(self, user_id: int, users_token: str) -> bool:
        """Delete a user by ID.

        Permanently deletes the user and all associated data.

        Args:
            user_id: ID of the user to delete
            users_token: Users management token from console

        Returns:
            True if deleted successfully

        Example:
            ```python
            await client.users.delete(123, users_token)
            ```
        """
        await self._request(
            "DELETE",
            f"/users/{user_id}",
            auth_token=users_token,
        )
        return True
