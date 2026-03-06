"""Basic usage example for PyPowens.

This example demonstrates:
- Initializing a user and obtaining an access token
- Listing available connectors (banks)
- Displaying basic information
"""

import asyncio

from pypowens import AsyncPowensClient


async def main():
    """Basic usage example."""
    # Initialize the client
    async with AsyncPowensClient(
        domain="your-domain",  # Replace with your Powens domain
        client_id="your-client-id",  # Replace with your client ID
        client_secret="your-client-secret",  # Replace with your client secret
    ) as client:
        # Step 1: Initialize a user and get permanent access token
        print("Initializing user...")
        user_token = await client.auth.init("user@example.com")

        print("✓ User authenticated")
        print(f"  Access Token: {user_token.access_token[:20]}...")
        print(f"  User ID: {user_token.user.id if user_token.user else 'N/A'}")
        print()

        # Step 2: List available bank connectors
        print("Fetching available banks...")
        connectors = await client.connectors.list()

        print(f"✓ Found {len(connectors)} connectors")
        print("\nFirst 5 banks:")
        for connector in connectors[:5]:
            print(f"  - {connector.name} (ID: {connector.id})")
        print()

        # Step 3: Get detailed info about a specific connector
        if connectors:
            connector_id = connectors[0].id
            print(f"Getting details for connector {connector_id}...")

            detailed_connector = await client.connectors.get(connector_id, expand="fields")

            print(f"✓ {detailed_connector.name}")
            print(f"  UUID: {detailed_connector.uuid}")
            print(f"  Capabilities: {', '.join(detailed_connector.capabilities or [])}")

            if detailed_connector.fields:
                print(f"  Authentication fields: {len(detailed_connector.fields)}")
                for field in detailed_connector.fields[:3]:
                    print(f"    - {field.label or field.name} ({field.type})")


if __name__ == "__main__":
    asyncio.run(main())
