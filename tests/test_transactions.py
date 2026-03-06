"""Tests for transactions endpoint."""

import pytest
from aioresponses import aioresponses

from pypowens import AsyncPowensClient


@pytest.mark.asyncio
async def test_list_transactions(
    client: AsyncPowensClient,
    base_url: str,
    access_token: str,
    mock_aiohttp: aioresponses,
):
    """Test listing transactions."""
    mock_response = {
        "transactions": [
            {
                "id": 1,
                "id_account": 100,
                "date": "2024-01-10",
                "wording": "Coffee Shop",
                "value": -5.50,
                "type": "card",
                "state": "parsed",
            },
            {
                "id": 2,
                "id_account": 100,
                "date": "2024-01-11",
                "wording": "Salary",
                "value": 3000.00,
                "type": "transfer",
                "state": "categorized",
            },
        ]
    }

    mock_aiohttp.get(
        f"{base_url}/users/me/transactions?limit=100&offset=0",
        payload=mock_response,
        status=200,
    )

    transactions = await client.transactions.list(access_token, limit=100)

    assert len(transactions) == 2
    assert transactions[0].id == 1
    assert transactions[0].wording == "Coffee Shop"
    assert transactions[0].value == -5.50
    assert transactions[1].id == 2
    assert transactions[1].value == 3000.00


@pytest.mark.asyncio
async def test_list_transactions_with_filters(
    client: AsyncPowensClient,
    base_url: str,
    access_token: str,
    mock_aiohttp: aioresponses,
):
    """Test listing transactions with date filters."""
    mock_response = {"transactions": []}

    mock_aiohttp.get(
        f"{base_url}/users/me/transactions?limit=50&offset=0&min_date=2024-01-01&max_date=2024-01-31",
        payload=mock_response,
        status=200,
    )

    transactions = await client.transactions.list(
        access_token,
        min_date="2024-01-01",
        max_date="2024-01-31",
        limit=50,
    )

    assert transactions == []


@pytest.mark.asyncio
async def test_get_transaction(
    client: AsyncPowensClient,
    base_url: str,
    access_token: str,
    mock_aiohttp: aioresponses,
):
    """Test getting a specific transaction."""
    mock_response = {
        "id": 123,
        "id_account": 100,
        "date": "2024-01-15",
        "wording": "Grocery Store",
        "value": -45.30,
        "type": "card",
        "state": "parsed",
    }

    mock_aiohttp.get(
        f"{base_url}/transactions/123",
        payload=mock_response,
        status=200,
    )

    transaction = await client.transactions.get(access_token, 123)

    assert transaction.id == 123
    assert transaction.wording == "Grocery Store"
    assert transaction.value == -45.30


@pytest.mark.asyncio
async def test_paginate_transactions(
    client: AsyncPowensClient,
    base_url: str,
    access_token: str,
    mock_aiohttp: aioresponses,
):
    """Test pagination through transactions."""
    # First page
    mock_aiohttp.get(
        f"{base_url}/users/me/transactions?limit=2&offset=0",
        payload={
            "transactions": [
                {
                    "id": i,
                    "id_account": 100,
                    "date": "2024-01-10",
                    "wording": f"Transaction {i}",
                    "value": -10.0,
                    "type": "card",
                    "state": "parsed",
                }
                for i in range(1, 3)
            ]
        },
        status=200,
    )

    # Second page (empty)
    mock_aiohttp.get(
        f"{base_url}/users/me/transactions?limit=2&offset=2",
        payload={"transactions": []},
        status=200,
    )

    transactions = []
    async for transaction in client.transactions.paginate(access_token, limit=2):
        transactions.append(transaction)

    assert len(transactions) == 2
    assert transactions[0].id == 1
    assert transactions[1].id == 2


@pytest.mark.asyncio
async def test_list_transactions_by_account(
    client: AsyncPowensClient,
    base_url: str,
    access_token: str,
    mock_aiohttp: aioresponses,
):
    """Test listing transactions for specific account."""
    mock_response = {
        "transactions": [
            {
                "id": 1,
                "id_account": 200,
                "date": "2024-01-10",
                "wording": "Payment",
                "value": -20.0,
                "type": "card",
                "state": "parsed",
            }
        ]
    }

    mock_aiohttp.get(
        f"{base_url}/users/me/accounts/200/transactions?limit=50&offset=0",
        payload=mock_response,
        status=200,
    )

    transactions = await client.transactions.list_by_account(
        access_token,
        200,
        limit=50,
    )

    assert len(transactions) == 1
    assert transactions[0].id_account == 200
