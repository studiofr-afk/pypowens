"""Base endpoint class with common HTTP request handling."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import aiohttp

from pypowens._tracing import record_exception, record_response, trace_request
from pypowens.exceptions import (
    AuthenticationError,
    NotFoundError,
    PowensAPIError,
    RateLimitError,
    ServerError,
    ValidationError,
)

if TYPE_CHECKING:
    from pypowens.client import AsyncPowensClient


class BaseEndpoint:
    """Base class for all API endpoints.

    Provides common request handling, error management, and authentication.
    """

    def __init__(self, client: AsyncPowensClient):
        self.client = client

    async def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
        data: dict[str, Any] | None = None,
        auth_token: str | None = None,
        headers: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        """Make an HTTP request to the Powens API.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE, PATCH)
            path: API endpoint path (e.g., '/users/me/accounts')
            params: Query parameters
            json: JSON request body
            data: Form data
            auth_token: Bearer token for authentication
            headers: Additional headers

        Returns:
            Response JSON data

        Raises:
            AuthenticationError: For 401 errors
            NotFoundError: For 404 errors
            ValidationError: For 400 errors
            RateLimitError: For 429 errors
            ServerError: For 5xx errors
            PowensAPIError: For other API errors
        """
        url = f"{self.client.base_url}{path}"

        # Build headers
        req_headers = headers.copy() if headers else {}
        if auth_token:
            req_headers["Authorization"] = f"Bearer {auth_token}"

        # Rate limiting
        async with self.client._semaphore:
            with trace_request(method, url) as span:
                try:
                    async with self.client.session.request(
                        method,
                        url,
                        params=params,
                        json=json,
                        data=data,
                        headers=req_headers,
                    ) as response:
                        response_data = await response.json()
                        record_response(span, response.status)

                        # Handle errors
                        if response.status >= 400:
                            await self._handle_error(response.status, response_data)

                        return response_data

                except aiohttp.ClientError as e:
                    record_exception(span, e)
                    raise PowensAPIError(f"Request failed: {str(e)}") from e

    async def _handle_error(self, status_code: int, response: dict[str, Any]) -> None:
        """Handle HTTP error responses.

        Args:
            status_code: HTTP status code
            response: Response JSON data

        Raises:
            Appropriate exception based on status code
        """
        error_message = response.get("error", response.get("message", "Unknown error"))
        if status_code == 401:
            raise AuthenticationError(error_message, status_code, response)
        elif status_code == 404:
            raise NotFoundError(error_message, status_code, response)
        elif status_code == 400:
            raise ValidationError(error_message, status_code, response)
        elif status_code == 429:
            raise RateLimitError(error_message, status_code, response)
        elif status_code >= 500:
            raise ServerError(error_message, status_code, response)
        else:
            raise PowensAPIError(error_message, status_code, response)
