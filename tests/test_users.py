"""Tests for users endpoint."""

import pytest
from aioresponses import aioresponses

from pypowens.client import AsyncPowensClient
from pypowens.exceptions import NotFoundError


@pytest.fixture
async def client():
    """Create client instance."""
    async with AsyncPowensClient(
        domain="test-domain",
        client_id="test-client-id",
        client_secret="test-client-secret",
    ) as client:
        yield client


@pytest.mark.asyncio
async def test_list_users(client):
    """Test listing all users."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users",
            payload={
                "users": [
                    {
                        "id": 123,
                        "signin": "2024-01-01T00:00:00Z",
                        "platform": "web",
                    },
                    {
                        "id": 456,
                        "signin": "2024-01-02T00:00:00Z",
                        "platform": "ios",
                    },
                ],
            },
        )

        users = await client.users.list("test-token")

        assert len(users) == 2
        assert users[0].id == 123
        assert users[0].platform == "web"
        assert users[1].id == 456
        assert users[1].platform == "ios"


@pytest.mark.asyncio
async def test_get_user(client):
    """Test getting a specific user."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/123",
            payload={
                "id": 123,
                "signin": "2024-01-01T00:00:00Z",
                "platform": "web",
            },
        )

        user = await client.users.get(123, "test-token")

        assert user.id == 123
        assert user.platform == "web"


@pytest.mark.asyncio
async def test_get_user_not_found(client):
    """Test getting a user that doesn't exist."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/999",
            status=404,
            payload={"error": "User not found"},
        )

        with pytest.raises(NotFoundError):
            await client.users.get(999, "test-token")


@pytest.mark.asyncio
async def test_delete_user(client):
    """Test deleting a user."""
    with aioresponses() as m:
        m.delete(
            "https://test-domain.biapi.pro/2.0/users/123",
            status=204,
        )

        result = await client.users.delete(123, "test-token")

        assert result is True
