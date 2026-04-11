"""Tests for invoices endpoint."""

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
async def test_list_invoices(client):
    """Test listing invoices."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/invoices",
            payload={
                "invoices": [
                    {
                        "id": 1,
                        "id_connection": 10,
                        "number": "INV-001",
                        "label": "Monthly subscription",
                        "status": "paid",
                        "date": "2024-01-15",
                        "total": {"value": 99.99, "currency": "EUR"},
                    },
                    {
                        "id": 2,
                        "id_connection": 10,
                        "number": "INV-002",
                        "label": "Annual license",
                        "status": "pending",
                        "date": "2024-02-01",
                        "total": {"value": 499.00, "currency": "EUR"},
                    },
                ],
            },
        )

        invoices = await client.invoices.list("test-token")

        assert len(invoices) == 2
        assert invoices[0].number == "INV-001"
        assert invoices[0].total.value == 99.99
        assert invoices[1].status == "pending"


@pytest.mark.asyncio
async def test_list_invoices_by_connection(client):
    """Test listing invoices filtered by connection."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/connections/10/invoices",
            payload={
                "invoices": [
                    {
                        "id": 1,
                        "id_connection": 10,
                        "number": "INV-001",
                        "status": "paid",
                        "date": "2024-01-15",
                    },
                ],
            },
        )

        invoices = await client.invoices.list("test-token", connection_id=10)

        assert len(invoices) == 1
        assert invoices[0].id_connection == 10


@pytest.mark.asyncio
async def test_get_invoice(client):
    """Test getting a specific invoice."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/invoices/1",
            payload={
                "id": 1,
                "id_connection": 10,
                "number": "INV-001",
                "label": "Monthly subscription",
                "status": "paid",
                "date": "2024-01-15",
                "total": {"value": 99.99, "currency": "EUR"},
                "items": [
                    {
                        "description": "Pro plan",
                        "quantity": 1.0,
                        "amount": {"value": 99.99, "currency": "EUR"},
                    }
                ],
                "customer": {
                    "name": "Test Customer",
                    "type": "individual",
                    "email": "test@example.com",
                },
            },
        )

        invoice = await client.invoices.get("test-token", 1)

        assert invoice.id == 1
        assert invoice.number == "INV-001"
        assert invoice.items is not None
        assert len(invoice.items) == 1
        assert invoice.items[0].description == "Pro plan"
        assert invoice.customer is not None
        assert invoice.customer.name == "Test Customer"
