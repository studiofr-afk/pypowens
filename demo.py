"""Quick demo script to verify pypowens installation.

This script can be run after installing pypowens to verify everything works.
Note: This demo requires valid Powens API credentials to actually work.
"""

import asyncio
import json
from pypowens import AsyncPowensClient


async def demo():
    """Demonstrate basic pypowens functionality."""
    print("=" * 70)
    print("PyPowens - AsyncIO Client for Powens API")
    print("=" * 70)
    print()
    
    print("✓ Successfully imported pypowens")
    print(f"✓ AsyncPowensClient class available: {AsyncPowensClient.__name__}")
    print()

    config = json.load(open("config.json"))
    
    async with AsyncPowensClient(
        domain=config["domain"],
        client_id=config["client_id"],
        client_secret=config["client_secret"],
        verify_ssl=False
    ) as client:
        
        print("✓ Successfully created AsyncPowensClient instance")

        await client.users.list(config["users_token"])

        await client.transactions.list(
            auth_token=config["auth_token"],
        )


if __name__ == "__main__":
    asyncio.run(demo())
