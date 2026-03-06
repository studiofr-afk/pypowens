"""Tests for data aggregation endpoints."""

import pytest
from aioresponses import aioresponses

from pypowens.client import AsyncPowensClient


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
async def test_list_account_types(client):
    """Test listing account types."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/account_types",
            payload={
                "account_types": [
                    {
                        "id": 1,
                        "id_parent": None,
                        "name": "Checking",
                        "weboob_type_id": 1,
                        "is_invest": False,
                    },
                    {
                        "id": 2,
                        "id_parent": None,
                        "name": "Savings",
                        "weboob_type_id": 2,
                        "is_invest": False,
                    },
                ],
            },
        )

        account_types = await client.account_types.list()

        assert len(account_types) == 2
        assert account_types[0].name == "Checking"
        assert account_types[1].name == "Savings"


@pytest.mark.asyncio
async def test_get_account_type(client):
    """Test getting a specific account type."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/account_types/1",
            payload={
                "id": 1,
                "id_parent": None,
                "name": "Checking",
                "weboob_type_id": 1,
                "is_invest": False,
            },
        )

        account_type = await client.account_types.get(1)

        assert account_type.id == 1
        assert account_type.name == "Checking"


@pytest.mark.asyncio
async def test_get_account_balance(client):
    """Test getting account balance."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/accounts/123/balances",
            payload={
                "balances": [
                    {
                        "id_account": 123,
                        "balance": 1250.50,
                        "date": "2024-01-01",
                    },
                ],
            },
        )

        balances = await client.balances.get("test-token", 123)

        assert len(balances) == 1
        assert balances[0].id_account == 123
        assert balances[0].balance == 1250.50


@pytest.mark.asyncio
async def test_list_currencies(client):
    """Test listing supported currencies."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/currencies",
            payload={
                "currencies": [
                    {"id": "EUR", "symbol": "€", "prefix": False, "crypto": False},
                    {"id": "USD", "symbol": "$", "prefix": True, "crypto": False},
                ],
            },
        )

        currencies = await client.currencies.list()

        assert len(currencies) == 2
        assert currencies[0].id == "EUR"
        assert currencies[0].symbol == "€"


@pytest.mark.asyncio
async def test_list_categories(client):
    """Test listing transaction categories."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/categories",
            payload={
                "categories": [
                    {"id": 1, "name": "Groceries", "color": "FF0000"},
                    {"id": 2, "name": "Transport", "color": "00FF00"},
                ],
            },
        )

        categories = await client.categories.list("test-token")

        assert len(categories) == 2
        assert categories[0].name == "Groceries"


@pytest.mark.asyncio
async def test_list_attachments(client):
    """Test listing transaction attachments."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/transactions/456/attachments",
            payload={
                "attachments": [
                    {
                        "id": 789,
                        "id_transaction": 456,
                        "file_url": "https://example.com/file.pdf",
                        "timestamp": "2024-01-01T00:00:00Z",
                    },
                ],
            },
        )

        attachments = await client.attachments.list("test-token", 456)

        assert len(attachments) == 1
        assert attachments[0].id_transaction == 456


@pytest.mark.asyncio
async def test_list_account_ownerships(client):
    """Test listing account ownerships."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/account_ownerships",
            payload={
                "account_ownerships": [
                    {
                        "id": 1,
                        "id_account": 123,
                        "role": "owner",
                        "ownership": "100.00",
                    },
                ],
            },
        )

        ownerships = await client.account_ownerships.list("test-token")

        assert len(ownerships) == 1
        assert ownerships[0].role == "owner"
