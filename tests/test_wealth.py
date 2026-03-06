"""Tests for wealth aggregation endpoints."""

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
async def test_list_investments(client):
    """Test listing investments."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/investments",
            payload={
                "investments": [
                    {
                        "id": 1,
                        "id_account": 123,
                        "label": "AAPL",
                        "quantity": 10.0,
                        "unitprice": 150.00,
                        "unitvalue": 150.50,
                        "valuation": 1505.0,
                    },
                    {
                        "id": 2,
                        "id_account": 123,
                        "label": "GOOGL",
                        "quantity": 5.0,
                        "unitprice": 140.00,
                        "unitvalue": 140.25,
                        "valuation": 701.25,
                    },
                ],
            },
        )

        investments = await client.investments.list("test-token")

        assert len(investments) == 2
        assert investments[0].label == "AAPL"
        assert investments[0].quantity == 10.0


@pytest.mark.asyncio
async def test_get_investment(client):
    """Test getting a specific investment."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/investments/1",
            payload={
                "id": 1,
                "id_account": 123,
                "label": "AAPL",
                "quantity": 10.0,
                "unitprice": 150.00,
                "unitvalue": 150.50,
                "valuation": 1505.0,
            },
        )

        investment = await client.investments.get("test-token", 1)

        assert investment.id == 1
        assert investment.label == "AAPL"


@pytest.mark.asyncio
async def test_get_investment_history(client):
    """Test getting investment history."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/investments/1/history",
            payload={
                "history": [
                    {
                        "id_investment": 1,
                        "date": "2024-01-01",
                        "unitvalue": 150.50,
                        "valuation": 1505.0,
                    },
                    {
                        "id_investment": 1,
                        "date": "2024-01-02",
                        "unitvalue": 151.00,
                        "valuation": 1510.0,
                    },
                ],
            },
        )

        history = await client.investments.get_history("test-token", 1)

        assert len(history) == 2
        assert history[0].unitvalue == 150.50


@pytest.mark.asyncio
async def test_list_market_orders(client):
    """Test listing market orders."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/marketorders",
            payload={
                "marketorders": [
                    {
                        "id": 1,
                        "id_account": 123,
                        "label": "Buy AAPL",
                        "date": "2024-01-01",
                        "quantity": 10.0,
                        "unitprice": 150.00,
                        "amount": 1500.0,
                        "direction": "buy",
                        "state": "executed",
                    },
                ],
            },
        )

        orders = await client.market_orders.list("test-token")

        assert len(orders) == 1
        assert orders[0].direction == "buy"


@pytest.mark.asyncio
async def test_get_market_order(client):
    """Test getting a specific market order."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/marketorders/1",
            payload={
                "id": 1,
                "id_account": 123,
                "label": "Buy AAPL",
                "date": "2024-01-01",
                "quantity": 10.0,
                "unitprice": 150.00,
                "amount": 1500.0,
                "direction": "buy",
                "state": "executed",
            },
        )

        order = await client.market_orders.get("test-token", 1)

        assert order.id == 1
        assert order.direction == "buy"


@pytest.mark.asyncio
async def test_list_pockets(client):
    """Test listing pockets."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/pockets",
            payload={
                "pockets": [
                    {
                        "id": 1,
                        "id_investment": 999,
                        "id_account": 123,
                        "label": "Free shares",
                        "quantity": 5.0,
                        "valuation": 750.0,
                    },
                ],
            },
        )

        pockets = await client.pockets.list("test-token")

        assert len(pockets) == 1
        assert pockets[0].label == "Free shares"


@pytest.mark.asyncio
async def test_get_pocket(client):
    """Test getting a specific pocket."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/pockets/1",
            payload={
                "id": 1,
                "id_investment": 999,
                "id_account": 123,
                "label": "Free shares",
                "quantity": 5.0,
                "valuation": 750.0,
            },
        )

        pocket = await client.pockets.get("test-token", 1)

        assert pocket.id == 1
        assert pocket.label == "Free shares"


@pytest.mark.asyncio
async def test_list_loan_amortizations(client):
    """Test listing loan amortizations."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/amortizations",
            payload={
                "amortizations": [
                    {
                        "id": 1,
                        "id_account": 123,
                        "date": "2024-01-01",
                        "debit": 1000.0,
                        "capital": 800.0,
                        "interest": 200.0,
                    },
                ],
            },
        )

        amortizations = await client.loan_amortizations.list("test-token")

        assert len(amortizations) == 1
        assert amortizations[0].capital == 800.0
