# Code Conventions

This document defines the coding standards and best practices for this project, with a primary focus on Python development.

## Python Code Style

### Functions and Methods

**Type Annotations:**
- Signatures shall always be typed, both the arguments and the return type
- Prefer standard `dict` and `list` over `typing.Dict` and `typing.List`
- Avoid `Union` in favor of `example1 | example2`
- Avoid `Optional` in favor of `example1 | None`

**Examples:**
```python
# Good
def process_data(items: list[str], config: dict[str, Any]) -> dict[str, int] | None:
    pass

# Avoid
from typing import Dict, List, Optional, Union
def process_data(items: List[str], config: Dict[str, Any]) -> Optional[Dict[str, int]]:
    pass
```

**Docstrings:**
- Include Google-style docstrings for all public functions and methods
- When return output depends on conditions, include a summary or table explaining the conditions
- Document parameters, return values, and raised exceptions
- Provide examples for complex functions

**Example:**
```python
def calculate_coverage(policy: dict, claims: list[dict]) -> dict[str, bool]:
    """Calculate coverage status for a policy based on claims.

    Args:
        policy: Policy details including coverage limits and terms
        claims: List of claim records to evaluate

    Returns:
        Dictionary mapping claim IDs to coverage status:
        - True: Claim is covered under policy
        - False: Claim is not covered

    Raises:
        ValueError: If policy or claims data is invalid

    Example:
        >>> policy = {"limit": 10000, "type": "comprehensive"}
        >>> claims = [{"id": "C1", "amount": 5000}]
        >>> calculate_coverage(policy, claims)
        {"C1": True}
    """
    pass
```

**Complexity:**
- Avoid high cognitive complexity in methods and functions
- Refactor complex logic into smaller, focused functions
- Use early returns to reduce nesting
- Extract complex conditionals into named functions

### Error Handling

**Natural Error Propagation:**
- Let missing environment variables raise their natural errors rather than checking and logging them explicitly
- The traceback provides clear information about the cause
- Code would fail anyway, so explicit checks add unnecessary complexity

**Example:**
```python
# Good - let it fail naturally
def get_api_key() -> str:
    return os.environ["API_KEY"]

# Avoid - unnecessary explicit checking
def get_api_key() -> str:
    if "API_KEY" not in os.environ:
        logger.error("API_KEY not found in environment")
        raise ValueError("API_KEY not found")
    return os.environ["API_KEY"]
```

**Explicit Error Handling:**
- Use explicit exception handling only when you need to transform or handle the error differently than default behavior
- Log errors that are caught and handled
- Do not log errors that are allowed to propagate naturally

**Example:**
```python
# Good - transform error with context
try:
    response = external_api.call()
except requests.RequestException as e:
    logger.error(f"Failed to call external API: {e}")
    raise ServiceUnavailableError("External service is down") from e

# Good - handle error and continue
try:
    optional_data = fetch_optional_data()
except DataNotFoundError:
    logger.info("Optional data not available, using defaults")
    optional_data = get_defaults()
```

## General Best Practices

### Code Organization
- Keep functions and methods focused on a single responsibility
- Use meaningful variable and function names that convey intent
- Avoid magic numbers - use named constants
- Group related functionality into modules

### Documentation
- Write code that is self-documenting through clear naming
- Add comments only when they explain "why", not "what"
- Keep comments up-to-date with code changes
- Document complex algorithms or business logic

### Testing Considerations
- Write code that is easy to test
- Avoid tight coupling between components
- Use dependency injection where appropriate
- Keep side effects explicit and minimal
