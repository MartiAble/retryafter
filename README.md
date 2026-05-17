# retryafter

Tiny Python helpers for parsing HTTP `Retry-After` headers.

`retryafter` converts both integer and HTTP-date `Retry-After` values into safe, non-negative retry delays. It is designed for API clients, webhook consumers, background workers, and rate-limit handlers that want a tiny dependency-free utility instead of a full HTTP client wrapper.

## Why

Many APIs respond with `429 Too Many Requests` or `503 Service Unavailable` and include a `Retry-After` header. In practice, that header may be:

- a number of seconds, for example `120`
- an HTTP date, for example `Sun, 17 May 2026 17:02:30 GMT`

This package normalizes both forms into a single integer delay in seconds.

## Installation

```bash
pip install retryafter
```

## Quick start

```python
from retryafter import get_retry_delay, parse_retry_after

parse_retry_after("120")
# 120

parse_retry_after("Sun, 17 May 2026 17:02:30 GMT")
# 150  # depends on current UTC time

headers = {"Retry-After": "30"}
delay = get_retry_delay(headers, default=5, max_delay=60)
# 30
```

## API

### `parse_retry_after(value, *, now=None, max_delay=None) -> int | None`

Parse a raw `Retry-After` value into a delay in seconds.

- Supports `int`, numeric strings, and HTTP-date strings
- Returns `None` for missing or invalid values
- Clamps past dates to `0`
- Optionally caps the result with `max_delay`

### `parse_retry_after_datetime(value) -> datetime | None`

Parse an HTTP-date value into a timezone-aware UTC `datetime`.

### `get_retry_delay(headers, *, default=None, now=None, max_delay=None) -> int | None`

Extract `Retry-After` from a dict-like header mapping and normalize it.

- Case-insensitive header lookup
- Returns `default` when the header is missing or invalid

## Example: requests/httpx style handling

```python
def compute_sleep_seconds(response) -> int:
    return get_retry_delay(response.headers, default=1, max_delay=300) or 1
```

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
pytest
```

## Repository layout

```text
src/retryafter/
tests/
.github/workflows/ci.yml
```

## Limitations

- This package only parses values; it does not perform sleeping, backoff, or retries.
- It assumes UTC-aware semantics for HTTP dates and normalizes parsed dates to UTC.
- It currently accepts only string or integer inputs, not arbitrary numeric types.
- PyPI publishing is not part of this repository automation yet.

## License

MIT
