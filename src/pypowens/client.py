"""Main AsyncPowensClient implementation."""

from __future__ import annotations

import asyncio
from types import TracebackType

import aiohttp

from pypowens.auth.endpoints import AuthEndpoint
from pypowens.data_aggregation.account_ownerships.endpoints import (
    AccountOwnershipsEndpoint,
)
from pypowens.data_aggregation.account_types.endpoints import AccountTypesEndpoint
from pypowens.data_aggregation.accounts.endpoints import AccountsEndpoint
from pypowens.data_aggregation.attachments.endpoints import AttachmentsEndpoint
from pypowens.data_aggregation.balances.endpoints import BalancesEndpoint
from pypowens.data_aggregation.credit_notes.endpoints import CreditNotesEndpoint
from pypowens.data_aggregation.currencies.endpoints import CurrenciesEndpoint
from pypowens.data_aggregation.indicators.endpoints import IndicatorsEndpoint
from pypowens.data_aggregation.invoices.endpoints import InvoicesEndpoint
from pypowens.data_aggregation.transactions.endpoints import TransactionsEndpoint
from pypowens.wealth_aggregation.investments.endpoints import InvestmentsEndpoint
from pypowens.wealth_aggregation.loan_amortizations.endpoints import (
    LoanAmortizationsEndpoint,
)
from pypowens.wealth_aggregation.market_orders.endpoints import MarketOrdersEndpoint
from pypowens.wealth_aggregation.pockets.endpoints import PocketsEndpoint
from pypowens.user_connections.connections.endpoints import ConnectionsEndpoint
from pypowens.user_connections.connectors.endpoints import ConnectorsEndpoint
from pypowens.user_connections.users.endpoints import UsersEndpoint


class AsyncPowensClient:
    """Async client for the Powens API.

    This client provides async/await access to all Powens API endpoints with
    automatic connection pooling, rate limiting, and error handling.

    Endpoints:
        - auth: Authentication (user init, temporary codes)
        - users: User management (list, get, delete)
        - connectors: Bank providers (list, get, search)
        - connections: Bank connections (list, get, update, delete)
        - accounts: Bank accounts (list, get, update)
        - transactions: Transactions (list, paginate, update)
        - account_types: Account types (list, get)
        - balances: Account balances (get)
        - currencies: Supported currencies (list)
        - attachments: Transaction attachments (list) - requires feature
        - account_ownerships: Account ownerships (list) - requires Check feature
        - invoices: Invoices (list, get)
        - credit_notes: Credit notes (list, get)
        - indicators: Banking indicators (get)
        - investments: Investments (list, get, history)
        - market_orders: Market orders (list, get)
        - pockets: Pockets/free shares (list, get)
        - loan_amortizations: Loan amortizations (list)

    Args:
        domain: Your Powens domain (e.g., 'your-domain' for your-domain.biapi.pro)
        client_id: Your Powens client ID
        client_secret: Your Powens client secret
        timeout: Request timeout in seconds (default: 30.0)
        max_retries: Maximum number of retry attempts (default: 3)
        max_concurrent: Maximum concurrent requests (default: 10)
        verify_ssl: Verify SSL certificates (default: True)

    Example:
        ```python
        async with AsyncPowensClient(
            domain="your-domain",
            client_id="client-id",
            client_secret="client-secret"
        ) as client:
            accounts = await client.accounts.list(token)
        ```
    """

    def __init__(
        self,
        domain: str,
        client_id: str,
        client_secret: str,
        *,
        timeout: float = 30.0,
        max_retries: int = 3,
        max_concurrent: int = 10,
        verify_ssl: bool = True,
    ):
        self.base_url = f"https://{domain}.biapi.pro/2.0"
        self.client_id = client_id
        self.client_secret = client_secret
        self.timeout = timeout
        self.max_retries = max_retries
        self.verify_ssl = verify_ssl

        # Rate limiting
        self._semaphore = asyncio.Semaphore(max_concurrent)

        # Session will be initialized in __aenter__
        self._session: aiohttp.ClientSession | None = None

        # Initialize endpoints
        self.auth = AuthEndpoint(self)
        self.users = UsersEndpoint(self)
        self.connectors = ConnectorsEndpoint(self)
        self.connections = ConnectionsEndpoint(self)
        self.accounts = AccountsEndpoint(self)
        self.transactions = TransactionsEndpoint(self)

        # Data aggregation endpoints
        self.account_types = AccountTypesEndpoint(self)
        self.balances = BalancesEndpoint(self)
        self.currencies = CurrenciesEndpoint(self)
        self.attachments = AttachmentsEndpoint(self)
        self.account_ownerships = AccountOwnershipsEndpoint(self)
        self.invoices = InvoicesEndpoint(self)
        self.credit_notes = CreditNotesEndpoint(self)
        self.indicators = IndicatorsEndpoint(self)

        # Wealth aggregation endpoints
        self.investments = InvestmentsEndpoint(self)
        self.market_orders = MarketOrdersEndpoint(self)
        self.pockets = PocketsEndpoint(self)
        self.loan_amortizations = LoanAmortizationsEndpoint(self)

    @property
    def session(self) -> aiohttp.ClientSession:
        """Get the aiohttp session.

        Raises:
            RuntimeError: If session is not initialized (client not used as context manager)
        """
        if self._session is None:
            raise RuntimeError(
                "Session not initialized. Use AsyncPowensClient as an async context manager:\n"
                "  async with AsyncPowensClient(...) as client:\n"
                "      ..."
            )
        return self._session

    async def __aenter__(self) -> AsyncPowensClient:
        """Enter async context manager - initialize aiohttp session."""
        connector = aiohttp.TCPConnector(
            limit=100,  # Total connection pool size
            limit_per_host=30,  # Connections per host
            ssl=self.verify_ssl,
        )

        timeout_config = aiohttp.ClientTimeout(total=self.timeout)

        self._session = aiohttp.ClientSession(
            connector=connector,
            timeout=timeout_config,
        )

        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Exit async context manager - close aiohttp session."""
        if self._session:
            await self._session.close()
            self._session = None

    async def close(self) -> None:
        """Close the client session.

        This method is provided for manual session management, but using
        the client as a context manager is recommended.
        """
        if self._session:
            await self._session.close()
            self._session = None
