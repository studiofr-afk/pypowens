# PyPowens

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

AsyncIO-based Python client for the [Powens API](https://docs.powens.com/).

## Features

- 🚀 **Fully async/await** - Built on aiohttp for high-performance async operations
- 📦 **Type-safe** - Comprehensive type hints with Pydantic models
- 🔐 **Secure** - Supports Bearer token authentication with automatic token management
- 🎯 **Comprehensive** - Covers all major Powens API endpoints:
  - User authentication
  - Connectors (banks/providers)
  - Connections
  - Bank accounts
  - Transactions
- 🔄 **Smart pagination** - Async generators for efficient data streaming
- ⚡ **Rate limiting** - Built-in concurrency control
- 🛡️ **Error handling** - Custom exceptions with retry logic

## Installation

```bash
pip install pypowens
```

## Quick Start

```python
import asyncio
from pypowens import AsyncPowensClient

async def main():
    async with AsyncPowensClient(
        domain="your-domain",
        client_id="your-client-id",
        client_secret="your-client-secret"
    ) as client:
        # Initialize user and get access token
        user = await client.auth.init("user@example.com")
        
        # List available connectors (banks)
        connectors = await client.connectors.list()
        
        # Get user's bank accounts
        accounts = await client.accounts.list(user.access_token)
        
        # Fetch transactions
        async for transaction in client.transactions.paginate(
            user.access_token,
            limit=100
        ):
            print(f"{transaction.date}: {transaction.wording} - {transaction.value}€")

if __name__ == "__main__":
    asyncio.run(main())
```

## API Coverage

### Authentication
- `client.auth.init()` - Create user and obtain permanent access token
- `client.auth.get_temp_code()` - Generate temporary code for webview

### Connectors
- `client.connectors.list()` - List all available bank providers
- `client.connectors.get()` - Get specific connector details

### Connections
- `client.connections.list()` - List user's bank connections
- `client.connections.get()` - Get specific connection

### Accounts
- `client.accounts.list()` - List all bank accounts
- `client.accounts.get()` - Get specific account
- `client.accounts.list_by_connection()` - Get accounts for a connection
- `client.accounts.update()` - Update account settings

### Transactions
- `client.transactions.list()` - List transactions with filters
- `client.transactions.paginate()` - Async generator for pagination
- `client.transactions.list_by_account()` - Get account-specific transactions

## Advanced Usage

### Pagination

```python
# Using async generators for efficient pagination
async for transaction in client.transactions.paginate(
    token,
    min_date="2024-01-01",
    max_date="2024-12-31",
    limit=100
):
    process_transaction(transaction)
```

### Error Handling

```python
from pypowens.exceptions import (
    PowensAPIError,
    AuthenticationError,
    RateLimitError
)

try:
    accounts = await client.accounts.list(token)
except AuthenticationError:
    print("Invalid or expired token")
except RateLimitError:
    print("Rate limit exceeded")
except PowensAPIError as e:
    print(f"API error: {e}")
```

### Custom Configuration

```python
client = AsyncPowensClient(
    domain="your-domain",
    client_id="client-id",
    client_secret="client-secret",
    timeout=60.0,              # Request timeout in seconds
    max_retries=3,             # Number of retry attempts
    max_concurrent=10,         # Max concurrent requests
)
```

## Development

```bash
# Clone repository
git clone https://github.com/yourusername/pypowens.git
cd pypowens

# Install with uv (recommended)
uv pip install -e ".[dev]"

# Or with pip
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black .
ruff check .

# Type checking
mypy src/pypowens
```

## Requirements

- Python 3.11+
- aiohttp >= 3.9.0
- pydantic >= 2.0.0
- python-dateutil >= 2.8.0

## Documentation

For detailed API documentation, visit [Powens API Documentation](https://docs.powens.com/documentation/).

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Disclaimer

This is an unofficial client library. It is not affiliated with or endorsed by Powens.
