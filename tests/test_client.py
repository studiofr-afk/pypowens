"""Tests for AsyncPowensClient."""

import pytest

from pypowens import AsyncPowensClient


@pytest.mark.asyncio
async def test_client_initialization(domain: str, client_id: str, client_secret: str):
    """Test client initialization."""
    client = AsyncPowensClient(
        domain=domain,
        client_id=client_id,
        client_secret=client_secret,
    )

    assert client.base_url == f"https://{domain}.biapi.pro/2.0"
    assert client.client_id == client_id
    assert client.client_secret == client_secret
    assert client.timeout == 30.0
    assert client.max_retries == 3


@pytest.mark.asyncio
async def test_client_context_manager(domain: str, client_id: str, client_secret: str):
    """Test client as async context manager."""
    async with AsyncPowensClient(
        domain=domain,
        client_id=client_id,
        client_secret=client_secret,
    ) as client:
        assert client._session is not None
        session = client.session  # Should not raise
        assert session is not None

    # Session should be closed after context exit
    assert client._session is None


@pytest.mark.asyncio
async def test_client_session_not_initialized():
    """Test accessing session before initialization raises error."""
    client = AsyncPowensClient(
        domain="test",
        client_id="id",
        client_secret="secret",
    )

    with pytest.raises(RuntimeError, match="Session not initialized"):
        _ = client.session


@pytest.mark.asyncio
async def test_client_custom_config(domain: str, client_id: str, client_secret: str):
    """Test client with custom configuration."""
    client = AsyncPowensClient(
        domain=domain,
        client_id=client_id,
        client_secret=client_secret,
        timeout=60.0,
        max_retries=5,
        max_concurrent=20,
    )

    assert client.timeout == 60.0
    assert client.max_retries == 5
    assert client._semaphore._value == 20


@pytest.mark.asyncio
async def test_client_has_endpoints(client: AsyncPowensClient):
    """Test client has all endpoint attributes."""
    assert hasattr(client, "auth")
    assert hasattr(client, "connectors")
    assert hasattr(client, "connections")
    assert hasattr(client, "accounts")
    assert hasattr(client, "transactions")
