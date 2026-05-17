from __future__ import annotations

from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from typing import Mapping


HeaderMapping = Mapping[str, str]


def parse_retry_after_datetime(value: str | None) -> datetime | None:
    """Parse an HTTP-date Retry-After value into an aware UTC datetime.

    Returns ``None`` when the value is empty or invalid.
    """
    if value is None:
        return None

    text = value.strip()
    if not text:
        return None

    try:
        dt = parsedate_to_datetime(text)
    except (TypeError, ValueError, IndexError, OverflowError):
        return None

    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    else:
        dt = dt.astimezone(UTC)

    return dt



def parse_retry_after(
    value: str | int | None,
    *,
    now: datetime | None = None,
    max_delay: int | None = None,
) -> int | None:
    """Parse a Retry-After value into a non-negative delay in seconds.

    Supports:
    - integer seconds
    - HTTP-date strings

    Returns ``None`` for invalid values.
    """
    delay: int | None

    if value is None:
        delay = None
    elif isinstance(value, int):
        delay = value
    else:
        text = value.strip()
        if not text:
            delay = None
        elif text.isdigit() or (text.startswith("+") and text[1:].isdigit()):
            delay = int(text)
        else:
            target = parse_retry_after_datetime(text)
            if target is None:
                delay = None
            else:
                base = now or datetime.now(UTC)
                if base.tzinfo is None:
                    base = base.replace(tzinfo=UTC)
                else:
                    base = base.astimezone(UTC)
                seconds = int((target - base).total_seconds())
                delay = max(0, seconds)

    if delay is None:
        return None

    delay = max(0, delay)

    if max_delay is not None:
        if max_delay < 0:
            raise ValueError("max_delay must be >= 0")
        delay = min(delay, max_delay)

    return delay



def get_retry_delay(
    headers: HeaderMapping | None,
    *,
    default: int | None = None,
    now: datetime | None = None,
    max_delay: int | None = None,
) -> int | None:
    """Extract and parse Retry-After from a header mapping.

    Header lookup is case-insensitive for common dict-like mappings.
    """
    if headers is None:
        return default

    raw = None
    if "Retry-After" in headers:
        raw = headers["Retry-After"]
    else:
        for key, value in headers.items():
            if key.lower() == "retry-after":
                raw = value
                break

    parsed = parse_retry_after(raw, now=now, max_delay=max_delay)
    return default if parsed is None else parsed
