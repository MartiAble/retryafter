# retryafter plan

## Chosen stack
- Python

## Package idea
- `retryafter`: a tiny Python library for parsing HTTP `Retry-After` headers into safe retry delays.

## Why this idea
- Small, focused, and broadly useful for API clients, scrapers, webhooks, and rate-limit handling.
- Easy to verify with deterministic tests.
- No runtime dependencies.

## MVP
- Parse integer `Retry-After` values as seconds.
- Parse HTTP-date `Retry-After` values into seconds relative to `now`.
- Extract and normalize `Retry-After` from mappings/headers.
- Support optional `default` and `max_delay` clamping.
- Return `None` for invalid or missing values.

## Release checklist
- [x] Pick a single focused use case
- [x] Define public API
- [x] Implement core parsing logic
- [x] Add tests for integer/date/invalid/clamped paths
- [x] Write README in English
- [x] Add CI workflow
- [x] Verify repository structure
- [ ] Publish package to PyPI (out of scope for this run)
- [ ] Add type checker/lint jobs beyond pytest (future)

## DX / API shape
- `parse_retry_after(value, *, now=None, max_delay=None) -> int | None`
- `get_retry_delay(headers, *, default=None, now=None, max_delay=None) -> int | None`
- `parse_retry_after_datetime(value) -> datetime | None`

## README structure
1. What problem it solves
2. Installation
3. Quick start
4. API reference
5. Behavior notes
6. Development
7. Limitations

## Architecture
- `src/retryafter/core.py`: implementation
- `src/retryafter/__init__.py`: public exports
- `tests/test_core.py`: behavior tests
- `.github/workflows/ci.yml`: test workflow
