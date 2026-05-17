from datetime import UTC, datetime

import pytest

from retryafter import get_retry_delay, parse_retry_after, parse_retry_after_datetime


FIXED_NOW = datetime(2026, 5, 17, 17, 0, 0, tzinfo=UTC)


def test_parse_seconds_string():
    assert parse_retry_after("120") == 120



def test_parse_seconds_int():
    assert parse_retry_after(45) == 45



def test_parse_http_date_to_delay():
    value = "Sun, 17 May 2026 17:02:30 GMT"
    assert parse_retry_after(value, now=FIXED_NOW) == 150



def test_parse_http_date_to_datetime():
    value = "Sun, 17 May 2026 17:02:30 GMT"
    result = parse_retry_after_datetime(value)
    assert result == datetime(2026, 5, 17, 17, 2, 30, tzinfo=UTC)



def test_past_http_date_clamps_to_zero():
    value = "Sun, 17 May 2026 16:59:50 GMT"
    assert parse_retry_after(value, now=FIXED_NOW) == 0



def test_invalid_value_returns_none():
    assert parse_retry_after("not-a-date") is None



def test_empty_value_returns_none():
    assert parse_retry_after("   ") is None



def test_negative_max_delay_raises():
    with pytest.raises(ValueError):
        parse_retry_after("5", max_delay=-1)



def test_max_delay_clamps_result():
    assert parse_retry_after("120", max_delay=60) == 60



def test_get_retry_delay_reads_case_insensitive_headers():
    headers = {"retry-after": "30"}
    assert get_retry_delay(headers) == 30



def test_get_retry_delay_returns_default_when_missing():
    assert get_retry_delay({}, default=10) == 10



def test_get_retry_delay_returns_default_when_invalid():
    assert get_retry_delay({"Retry-After": "later maybe"}, default=7) == 7
