"""Example: Fetch and analyze transactions.

This example demonstrates:
- Fetching transactions with date filters
- Using pagination for large datasets
- Analyzing transaction patterns
- Calculating statistics
"""

import asyncio
from collections import defaultdict
from datetime import datetime, timedelta

from pypowens import AsyncPowensClient


async def main():
    """Fetch and analyze transactions."""
    async with AsyncPowensClient(
        domain="your-domain",
        client_id="your-client-id",
        client_secret="your-client-secret",
    ) as client:
        # Authenticate
        print("Authenticating user...")
        user_token = await client.auth.init("user@example.com")
        access_token = user_token.access_token
        print("✓ Authenticated\n")

        # Calculate date range (last 30 days)
        today = datetime.now()
        thirty_days_ago = today - timedelta(days=30)
        min_date = thirty_days_ago.strftime("%Y-%m-%d")
        max_date = today.strftime("%Y-%m-%d")

        print(f"Fetching transactions from {min_date} to {max_date}...")

        # Method 1: Fetch a batch of transactions
        transactions = await client.transactions.list(
            access_token,
            min_date=min_date,
            max_date=max_date,
            limit=100,
        )

        print(f"✓ Fetched {len(transactions)} transactions\n")

        if not transactions:
            print("No transactions found in this period.")
            return

        # Display recent transactions
        print("=" * 80)
        print("Recent Transactions:")
        print("=" * 80)

        for transaction in transactions[:10]:
            date = transaction.date
            wording = transaction.wording[:40]
            value = transaction.value
            type_info = transaction.type

            # Format value with color indicator
            sign = "+" if value > 0 else ""
            print(f"{date} | {wording:<40} | {sign}{value:>10.2f} € ({type_info})")

        if len(transactions) > 10:
            print(f"\n... and {len(transactions) - 10} more transactions")

        # Analyze transaction patterns
        print("\n" + "=" * 80)
        print("Transaction Analysis:")
        print("=" * 80)

        # Calculate statistics
        total_income = sum(t.value for t in transactions if t.value > 0)
        total_expenses = sum(t.value for t in transactions if t.value < 0)
        net_balance = total_income + total_expenses

        print(f"\n💰 Total Income:   {total_income:>12.2f} €")
        print(f"💸 Total Expenses: {total_expenses:>12.2f} €")
        print(f"📊 Net Balance:    {net_balance:>12.2f} €")

        # Group by transaction type
        by_type = defaultdict(list)
        for transaction in transactions:
            by_type[transaction.type].append(transaction)

        print("\n📈 Transactions by Type:")
        for trans_type, trans_list in sorted(
            by_type.items(), key=lambda x: len(x[1]), reverse=True
        ):
            count = len(trans_list)
            total = sum(t.value for t in trans_list)
            print(f"  {trans_type:<20} {count:>3} transactions | {total:>12.2f} €")

        # Method 2: Using pagination for large datasets
        print("\n" + "=" * 80)
        print("Demonstrating pagination (fetching all transactions):")
        print("=" * 80)

        all_transactions = []
        async for transaction in client.transactions.paginate(
            access_token,
            min_date=min_date,
            max_date=max_date,
            limit=50,
        ):
            all_transactions.append(transaction)

            # Print progress every 50 transactions
            if len(all_transactions) % 50 == 0:
                print(f"  Fetched {len(all_transactions)} transactions...")

        print(f"\n✓ Total transactions fetched via pagination: {len(all_transactions)}")

        # Find largest expense and income
        if transactions:
            largest_expense = min(transactions, key=lambda t: t.value)
            largest_income = max(transactions, key=lambda t: t.value)

            print("\n📉 Largest Expense:")
            print(f"  {largest_expense.date} | {largest_expense.wording}")
            print(f"  Amount: {largest_expense.value:.2f} €")

            print("\n📈 Largest Income:")
            print(f"  {largest_income.date} | {largest_income.wording}")
            print(f"  Amount: {largest_income.value:.2f} €")


if __name__ == "__main__":
    asyncio.run(main())
