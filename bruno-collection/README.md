# Powens API - Bruno Collection

Complete Bruno collection for the Powens API v2.0 with all endpoints organized by category.

## Getting Started

1. **Install Bruno**: Download from [usebruno.com](https://www.usebruno.com/)

2. **Open Collection**: 
   - Open Bruno
   - Click "Open Collection"
   - Select this `bruno-collection` folder

3. **Configure Environment**:
   - Select "Development" environment from dropdown
   - Update these variables in `environments/Development.bru`:
     - `domain`: Your Powens domain (e.g., "your-domain" for your-domain.biapi.pro)
     - `clientId`: Your client ID from Powens console
     - `clientSecret`: Your client secret from Powens console

## Authentication Flow

### Initial Setup

1. **Initialize User** (`auth/init-user.bru`):
   - Run this first to get an `auth_token`
   - Copy the token from response
   - Set it as `authToken` variable in environment

2. **Get Users Token** (if needed):
   - For user management endpoints, get a special "users" token from Powens console
   - Set it as `usersToken` variable

### Making Requests

Most endpoints require the `authToken` in the Bearer authorization header. This is configured automatically using the `{{authToken}}` variable.

## Collection Structure

### 📁 Authentication
- Initialize user (with/without external ID)
- Get temporary code for token exchange

### 📁 User Management
- List all users (requires users token)
- Get specific user
- Delete user

### 📁 Connectors (Bank Providers)
- List all available banks
- Get connector details
- No authentication required

### 📁 Connections
- List user's bank connections
- Get connection details
- Delete connection

### 📁 Accounts
- List all accounts
- Get account details
- View by connection or globally

### 📁 Transactions
- List all transactions (with filters)
- Get transaction details
- List by account

### 📁 Data Aggregation
- Account types (reference data)
- Account balances over time
- Supported currencies
- Transaction categories (requires feature)
- Transaction attachments (requires feature)
- Account ownerships (requires Check feature)

### 📁 Wealth Aggregation
- Investments (stocks, funds, bonds)
- Investment history
- Market orders (buy/sell)
- Pockets (free shares/RSUs)
- Loan amortization schedules

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `domain` | Your Powens domain | ✅ Yes |
| `baseUrl` | Full API base URL (auto-constructed) | ✅ Yes |
| `clientId` | Client ID from console | ✅ Yes |
| `clientSecret` | Client secret from console | ✅ Yes |
| `authToken` | User access token (from init-user) | ✅ Yes |
| `usersToken` | Special users token (for user mgmt) | Only for user endpoints |
| `userId` | User ID for testing | No (use "me" or actual ID) |
| `accountId` | Account ID for testing | No |
| `connectionId` | Connection ID for testing | No |
| `transactionId` | Transaction ID for testing | No |

## Query Parameters

Many requests include optional query parameters (prefixed with `~` in Bruno). Enable/disable them as needed:

- **Pagination**: `limit`, `offset`
- **Filtering**: `min_date`, `max_date`
- **Expansion**: `expand` to include related resources

## Response Formats

All responses are in JSON format. Common patterns:

```json
{
  "accounts": [...],
  "total": 5,
  "limit": 50,
  "offset": 0
}
```

## Error Handling

Standard HTTP status codes:
- `200`: Success
- `201`: Created
- `204`: No Content (successful deletion)
- `400`: Bad Request (validation error)
- `401`: Unauthorized (invalid/missing token)
- `404`: Not Found
- `429`: Rate Limited
- `500`: Server Error

## Features Requiring Special Access

Some endpoints require specific features enabled on your Powens account:

- **Categorization**: Transaction categories
- **Attachments**: Transaction receipts/invoices
- **Check**: Account ownership information

Contact Powens support to enable these features.

## API Documentation

For full API documentation, visit: https://docs.powens.com/

## Python Client

This collection mirrors the pypowens Python package. Install it:

```bash
pip install pypowens
```

Usage:
```python
from pypowens import AsyncPowensClient

async with AsyncPowensClient(
    domain="your-domain",
    client_id="your-client-id",
    client_secret="your-client-secret"
) as client:
    accounts = await client.accounts.list(token)
```

## Support

- Powens Documentation: https://docs.powens.com/
- Bruno Documentation: https://docs.usebruno.com/
- pypowens Repository: https://github.com/your-repo/pypowens
