"""Shared test fixtures and configuration."""

import pytest
from aioresponses import aioresponses

from pypowens import AsyncPowensClient


@pytest.fixture
def domain() -> str:
    """Test domain."""
    return "test-domain"


@pytest.fixture
def client_id() -> str:
    """Test client ID."""
    return "test-client-id"


@pytest.fixture
def client_secret() -> str:
    """Test client secret."""
    return "test-client-secret"


@pytest.fixture
def base_url(domain: str) -> str:
    """Test base URL."""
    return f"https://{domain}.biapi.pro/2.0"


@pytest.fixture
def access_token() -> str:
    """Test access token."""
    return "test-access-token-123"


@pytest.fixture
async def client(domain: str, client_id: str, client_secret: str) -> AsyncPowensClient:
    """Create test client."""
    async with AsyncPowensClient(
        domain=domain,
        client_id=client_id,
        client_secret=client_secret,
    ) as client:
        yield client


@pytest.fixture
def mock_aiohttp():
    """Mock aiohttp responses."""
    with aioresponses() as m:
        yield m
