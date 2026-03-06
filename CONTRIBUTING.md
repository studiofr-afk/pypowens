# Contributing to PyPowens

Thank you for considering contributing to PyPowens! This document provides guidelines for contributing to the project.

## Development Setup

### Prerequisites

- Python 3.11 or higher
- Git

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/studiofr-afk/pypowens.git
   cd pypowens
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

## Development Workflow

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=pypowens --cov-report=html

# Run specific test file
pytest tests/test_client.py

# Run with verbose output
pytest -v
```

### Code Quality

```bash
# Format code with Black
black src/ tests/ examples/

# Lint with Ruff
ruff check src/ tests/ examples/

# Type checking with MyPy
mypy src/pypowens
```

### Pre-commit Checklist

Before submitting a pull request, ensure:

- [ ] All tests pass (`pytest`)
- [ ] Code is formatted (`black .`)
- [ ] No linting errors (`ruff check .`)
- [ ] Type hints are correct (`mypy src/pypowens`)
- [ ] Test coverage is maintained or improved
- [ ] Documentation is updated if needed
- [ ] CHANGELOG.md is updated

## Coding Standards

### Code Style

- Follow PEP 8 guidelines
- Use Black for automatic formatting (line length: 100)
- Use type hints for all functions and methods
- Write docstrings for all public APIs (Google style)

### Example Function

```python
async def fetch_data(
    token: str,
    *,
    limit: int = 100,
    offset: int = 0,
) -> list[dict[str, Any]]:
    """Fetch data from the API.
    
    Args:
        token: Authentication token
        limit: Maximum number of items to return
        offset: Pagination offset
        
    Returns:
        List of data items
        
    Raises:
        AuthenticationError: If token is invalid
        
    Example:
        ```python
        data = await fetch_data(token, limit=50)
        ```
    """
    # Implementation
    pass
```

### Testing Guidelines

- Write tests for all new features
- Maintain or improve test coverage
- Use pytest fixtures for common setup
- Mock external API calls with aioresponses
- Test both success and error cases

### Example Test

```python
@pytest.mark.asyncio
async def test_feature(client: AsyncPowensClient, mock_aiohttp: aioresponses):
    """Test feature description."""
    # Arrange
    mock_aiohttp.get(
        "https://test.biapi.pro/2.0/endpoint",
        payload={"result": "data"},
        status=200,
    )
    
    # Act
    result = await client.feature.method()
    
    # Assert
    assert result.field == "expected_value"
```

## Pull Request Process

1. **Fork the repository**

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write code
   - Add tests
   - Update documentation

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "feat: add new feature"
   ```
   
   Use conventional commits format:
   - `feat:` for new features
   - `fix:` for bug fixes
   - `docs:` for documentation changes
   - `test:` for test additions/changes
   - `refactor:` for code refactoring
   - `chore:` for maintenance tasks

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Open a Pull Request**
   - Provide a clear title and description
   - Reference any related issues
   - Ensure all checks pass

## Reporting Issues

When reporting issues, please include:

- Python version
- PyPowens version
- Operating system
- Minimal code to reproduce the issue
- Expected behavior
- Actual behavior
- Error messages and stack traces

## Feature Requests

We welcome feature requests! Please:

- Check if the feature has already been requested
- Provide a clear use case
- Explain why it would be useful
- Consider submitting a PR if you can implement it

## Questions and Support

- Check the documentation first
- Search existing issues
- Open a new issue with the "question" label

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help maintain a positive community

Thank you for contributing to PyPowens! 🎉
