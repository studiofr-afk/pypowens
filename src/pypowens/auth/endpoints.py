"""Authentication endpoint."""

from __future__ import annotations

from typing import Any

from pypowens.base import BaseEndpoint
from pypowens.user_connections.users.models import TempCode, UserToken


class AuthEndpoint(BaseEndpoint):
    """Authentication endpoint for user management and token generation."""

    async def init(
        self,
        email: str | None = None,
        *,
        external_id: str | None = None,
        **extra_fields: Any,
    ) -> UserToken:
        """Initialize a user and get permanent access token.

        Creates a new user or returns existing user with a permanent access token.

        Args:
            email: User email address
            external_id: External user ID from your system
            **extra_fields: Additional user metadata

        Returns:
            UserToken with access_token and user information

        Example:
            ```python
            token_info = await client.auth.init("user@example.com")
            access_token = token_info.access_token
            ```
        """
        data = {
            "client_id": self.client.client_id,
            "client_secret": self.client.client_secret,
        }

        if email:
            data["email"] = email
        if external_id:
            data["external_id"] = external_id

        # Add any extra metadata
        data.update(extra_fields)

        response = await self._request(
            "POST",
            "/auth/init",
            data=data,
        )

        return UserToken.model_validate(response)

    async def get_temp_code(
        self,
        auth_token: str,
        *,
        redirect_uri: str | None = None,
    ) -> TempCode:
        """Generate a temporary authentication code for webview.

        Args:
            auth_token: User's permanent access token
            redirect_uri: Optional redirect URI after authentication

        Returns:
            TempCode with temporary code

        Example:
            ```python
            temp_code = await client.auth.get_temp_code(access_token)
            webview_url = f"https://domain.biapi.pro/auth/webview/{temp_code.code}"
            ```
        """
        params = {}
        if redirect_uri:
            params["redirect_uri"] = redirect_uri

        response = await self._request(
            "GET",
            "/auth/token/code",
            params=params,
            auth_token=auth_token,
        )

        return TempCode.model_validate(response)

    async def renew_token(self, user_id: int, users_token: str) -> UserToken:
        """Renew the user token.

        Args:
            user_id: The ID of the user whose token is to be renewed,
            users_token: Users management token

        Returns:
            New bearer access token

        Example:
            ```python
            await client.auth.renew_token(user_id="your-user-id")
            ```
        """
        data = {
            "id_user": user_id,
            "client_id": self.client.client_id,
            "client_secret": self.client.client_secret,
            "grant_type": "client_credentials",
        }

        response = await self._request("POST", "/auth/renew", data=data, auth_token=users_token)

        return UserToken.model_validate(response)
