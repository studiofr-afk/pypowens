"""Tests for authentication endpoint."""

import pytest
from aioresponses import aioresponses

from pypowens import AsyncPowensClient


@pytest.mark.asyncio
async def test_auth_init(
    client: AsyncPowensClient,
    base_url: str,
    client_id: str,
    client_secret: str,
    mock_aiohttp: aioresponses,
):
    """Test user initialization."""
    mock_response = {
        "access_token": "generated-token-abc123",
        "token_type": "Bearer",
        "expires_in": 3600,
        "user": {
            "id": 1,
            "platform": "test",
            "signin": "2024-01-15T10:30:00Z",
            "email": "test@example.com",
        },
    }

    mock_aiohttp.post(
        f"{base_url}/auth/init",
        payload=mock_response,
        status=200,
    )

    result = await client.auth.init("test@example.com")

    assert result.access_token == "generated-token-abc123"
    assert result.token_type == "Bearer"
    assert result.expires_in == 3600
    assert result.user is not None
    assert result.user.id == 1
    assert result.user.email == "test@example.com"


@pytest.mark.asyncio
async def test_auth_init_with_external_id(
    client: AsyncPowensClient,
    base_url: str,
    mock_aiohttp: aioresponses,
):
    """Test user initialization with external ID."""
    mock_response = {
        "access_token": "token-123",
        "token_type": "Bearer",
        "user": {
            "id": 2,
            "platform": "test",
            "external_id": "ext-user-456",
        },
    }

    mock_aiohttp.post(
        f"{base_url}/auth/init",
        payload=mock_response,
        status=200,
    )

    result = await client.auth.init(external_id="ext-user-456")

    assert result.access_token == "token-123"
    assert result.user is not None
    assert result.user.id == 2


@pytest.mark.asyncio
async def test_get_temp_code(
    client: AsyncPowensClient,
    base_url: str,
    access_token: str,
    mock_aiohttp: aioresponses,
):
    """Test temporary code generation."""
    mock_response = {
        "code": "temp-code-xyz",
        "expires_at": "2024-01-15T11:00:00Z",
    }

    mock_aiohttp.get(
        f"{base_url}/auth/token/code",
        payload=mock_response,
        status=200,
    )

    result = await client.auth.get_temp_code(access_token)

    assert result.code == "temp-code-xyz"
    assert result.expires_at is not None
