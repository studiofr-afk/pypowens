"""Tests for exceptions."""

from pypowens.exceptions import (
    AuthenticationError,
    NotFoundError,
    PowensAPIError,
    RateLimitError,
    ServerError,
    ValidationError,
)


def test_powens_api_error():
    """Test base PowensAPIError."""
    error = PowensAPIError("Test error", status_code=400)

    assert str(error) == "[400] Test error"
    assert error.status_code == 400
    assert error.message == "Test error"


def test_powens_api_error_without_status():
    """Test PowensAPIError without status code."""
    error = PowensAPIError("Test error")

    assert str(error) == "Test error"
    assert error.status_code is None


def test_authentication_error():
    """Test AuthenticationError."""
    error = AuthenticationError("Invalid token", status_code=401)

    assert isinstance(error, PowensAPIError)
    assert error.status_code == 401
    assert "Invalid token" in str(error)


def test_not_found_error():
    """Test NotFoundError."""
    error = NotFoundError("Resource not found", status_code=404)

    assert isinstance(error, PowensAPIError)
    assert error.status_code == 404


def test_validation_error():
    """Test ValidationError."""
    error = ValidationError("Invalid input", status_code=400)

    assert isinstance(error, PowensAPIError)
    assert error.status_code == 400


def test_rate_limit_error():
    """Test RateLimitError."""
    error = RateLimitError("Too many requests", status_code=429)

    assert isinstance(error, PowensAPIError)
    assert error.status_code == 429


def test_server_error():
    """Test ServerError."""
    error = ServerError("Internal server error", status_code=500)

    assert isinstance(error, PowensAPIError)
    assert error.status_code == 500


def test_error_with_response():
    """Test error with response data."""
    response_data = {"error": "test", "details": "more info"}
    error = PowensAPIError("Error", status_code=400, response=response_data)

    assert error.response == response_data
    assert error.response["details"] == "more info"
