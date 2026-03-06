# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-01-29

### Added
- Initial release of PyPowens
- AsyncIO-based client for Powens API v2.0
- Complete authentication support (permanent tokens, temporary codes)
- Full CRUD operations for:
  - Connectors (banks/providers)
  - Connections (user bank connections)
  - Accounts (bank accounts)
  - Transactions (bank transactions)
- Pydantic models for all API resources with type safety
- Async pagination support for large datasets
- Built-in rate limiting and connection pooling
- Comprehensive error handling with custom exceptions
- Type hints throughout the codebase (PEP 561)
- Unit tests with pytest-asyncio and aioresponses
- 75% test coverage
- Complete documentation with usage examples
- Three example scripts:
  - Basic usage and connector listing
  - Account fetching and balance display
  - Transaction analysis with pagination

### Features
- Context manager support for automatic resource cleanup
- Configurable timeout and retry logic
- Concurrent request limiting with semaphore
- Support for query parameter expansion
- Date filtering for transactions
- Account filtering by connection

[0.1.0]: https://github.com/yourusername/pypowens/releases/tag/v0.1.0
