"""Tests for credit notes endpoint."""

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
async def test_list_credit_notes(client):
    """Test listing credit notes."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/credit_notes",
            payload={
                "credit_notes": [
                    {
                        "id": 1,
                        "id_connection": 10,
                        "id_invoice": 100,
                        "number": "CN-001",
                        "status": "issued",
                        "reason": "duplicate",
                        "date": "2024-01-20",
                        "total": {"value": 50.00, "currency": "EUR"},
                    },
                ],
            },
        )

        credit_notes = await client.credit_notes.list("test-token")

        assert len(credit_notes) == 1
        assert credit_notes[0].number == "CN-001"
        assert credit_notes[0].total.value == 50.00
        assert credit_notes[0].reason == "duplicate"


@pytest.mark.asyncio
async def test_list_credit_notes_by_connection(client):
    """Test listing credit notes filtered by connection."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/connections/10/credit_notes",
            payload={
                "credit_notes": [
                    {
                        "id": 1,
                        "id_connection": 10,
                        "number": "CN-001",
                        "date": "2024-01-20",
                    },
                ],
            },
        )

        credit_notes = await client.credit_notes.list(
            "test-token", connection_id=10
        )

        assert len(credit_notes) == 1


@pytest.mark.asyncio
async def test_list_credit_notes_by_invoice(client):
    """Test listing credit notes filtered by invoice."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/invoices/100/credit_notes",
            payload={
                "credit_notes": [
                    {
                        "id": 1,
                        "id_invoice": 100,
                        "number": "CN-001",
                        "date": "2024-01-20",
                    },
                ],
            },
        )

        credit_notes = await client.credit_notes.list(
            "test-token", invoice_id=100
        )

        assert len(credit_notes) == 1
        assert credit_notes[0].id_invoice == 100


@pytest.mark.asyncio
async def test_get_credit_note(client):
    """Test getting a specific credit note."""
    with aioresponses() as m:
        m.get(
            "https://test-domain.biapi.pro/2.0/users/me/credit_notes/1",
            payload={
                "id": 1,
                "id_connection": 10,
                "id_invoice": 100,
                "number": "CN-001",
                "label": "Refund for duplicate",
                "status": "issued",
                "type": "full",
                "reason": "duplicate",
                "date": "2024-01-20",
                "total": {"value": 50.00, "currency": "EUR"},
            },
        )

        credit_note = await client.credit_notes.get("test-token", 1)

        assert credit_note.id == 1
        assert credit_note.number == "CN-001"
        assert credit_note.type == "full"
        assert credit_note.total.value == 50.00
