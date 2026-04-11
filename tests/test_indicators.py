"""Tests for indicators endpoint."""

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
async def test_get_indicators(client):
    """Test getting user indicators."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/indicators",
            payload={
                "id_user": 123,
                "indicators": {
                    "income": {"value": 3000.00, "currency": "EUR"},
                    "outcome": {"value": 2500.00, "currency": "EUR"},
                    "balance": {"value": 500.00, "currency": "EUR"},
                    "monthly": [
                        {
                            "month": "2024-01",
                            "income": {"value": 3000.00, "currency": "EUR"},
                            "outcome": {"value": 2500.00, "currency": "EUR"},
                            "balance": {"value": 500.00, "currency": "EUR"},
                        },
                    ],
                    "details": {
                        "income": {"value": 3000.00, "currency": "EUR"},
                        "outcome": {"value": 2500.00, "currency": "EUR"},
                        "gambling": {"total": {"value": 0.0, "currency": "EUR"}, "count": 0},
                        "loans": {"total": {"value": 500.00, "currency": "EUR"}, "count": 1},
                        "return_debit": {"total": {"value": 0.0, "currency": "EUR"}, "count": 0},
                    },
                },
            },
        )

        indicators = await client.indicators.get("test-token")

        assert indicators.id_user == 123
        assert indicators.indicators is not None
        assert indicators.indicators.income.value == 3000.00
        assert indicators.indicators.outcome.value == 2500.00
        assert indicators.indicators.monthly is not None
        assert len(indicators.indicators.monthly) == 1
        assert indicators.indicators.monthly[0].month == "2024-01"
        assert indicators.indicators.details is not None
        assert indicators.indicators.details.gambling.count == 0
        assert indicators.indicators.details.loans.total.value == 500.00
