"""Custom exceptions for PyPowens."""

from __future__ import annotations


class PowensAPIError(Exception):
    """Base exception for all Powens API errors."""

    def __init__(self, message: str, status_code: int | None = None, response: dict | None = None):
        self.message = message
        self.status_code = status_code
        self.response = response
        super().__init__(self.message)

    def __str__(self) -> str:
        if self.status_code:
            return f"[{self.status_code}] {self.message}"
        return self.message


class AuthenticationError(PowensAPIError):
    """Raised when authentication fails."""

    pass


class RateLimitError(PowensAPIError):
    """Raised when API rate limit is exceeded."""

    pass


class NotFoundError(PowensAPIError):
    """Raised when a resource is not found."""

    pass


class ValidationError(PowensAPIError):
    """Raised when request validation fails."""

    pass


class ServerError(PowensAPIError):
    """Raised when the server returns a 5xx error."""

    pass
