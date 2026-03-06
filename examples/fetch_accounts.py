"""Example: Fetch and display user's bank accounts.

This example demonstrates:
- Authenticating a user
- Listing all bank accounts
- Displaying account details including balances
"""

import asyncio

from pypowens import AsyncPowensClient


async def main():
    """Fetch and display bank accounts."""
    async with AsyncPowensClient(
        domain="your-domain",
        client_id="your-client-id",
        client_secret="your-client-secret",
    ) as client:
        # Authenticate user
        print("Authenticating user...")
        user_token = await client.auth.init("user@example.com")
        access_token = user_token.access_token
        print("✓ Authenticated\n")

        # Fetch all accounts
        print("Fetching accounts...")
        accounts = await client.accounts.list(access_token)

        if not accounts:
            print("No accounts found.")
            return

        print(f"✓ Found {len(accounts)} accounts\n")

        # Display account details
        print("=" * 70)
        total_balance = 0.0

        for account in accounts:
            print(f"\n{account.name}")
            print(f"  Type: {account.type}")
            print(f"  Number: {account.number or 'N/A'}")
            print(f"  IBAN: {account.iban or 'N/A'}")

            # Format balance
            symbol = account.currency.symbol or account.currency.id
            balance_str = f"{account.balance:,.2f} {symbol}"
            print(f"  Balance: {balance_str}")

            if account.coming is not None:
                coming_str = f"{account.coming:,.2f} {symbol}"
                print(f"  Coming: {coming_str}")

            # Status
            if account.disabled:
                print("  Status: ⚠️  Disabled")
            elif account.deleted:
                print("  Status: ❌ Deleted")
            else:
                print("  Status: ✓ Active")

            # Calculate total (for same currency)
            if account.currency.id == "EUR":
                total_balance += account.balance

        print("\n" + "=" * 70)
        print(f"\nTotal Balance (EUR): {total_balance:,.2f} €")

        # Demonstrate account filtering by connection
        if accounts:
            connection_id = accounts[0].id_connection
            print(f"\n\nFetching accounts for connection {connection_id}...")
            connection_accounts = await client.accounts.list_by_connection(
                access_token, connection_id
            )
            print(f"✓ Found {len(connection_accounts)} accounts in this connection")


if __name__ == "__main__":
    asyncio.run(main())
