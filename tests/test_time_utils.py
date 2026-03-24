"""Unit tests for time_utils — no InfluxDB required."""

from datetime import datetime, timedelta, timezone

import pytest

from evonith_mcp.utils.time_utils import parse_time_range, to_influx_ts


class TestParseTimeRange:

    def test_last_hours(self):
        start, end = parse_time_range("last 8h")
        delta = end - start
        assert abs(delta.total_seconds() - 8 * 3600) < 5

    def test_last_minutes(self):
        start, end = parse_time_range("last 30m")
        delta = end - start
        assert abs(delta.total_seconds() - 30 * 60) < 5

    def test_last_days(self):
        start, end = parse_time_range("last 7d")
        delta = end - start
        assert abs(delta.total_seconds() - 7 * 86400) < 5

    def test_today_starts_at_midnight(self):
        start, end = parse_time_range("today")
        assert start.hour == 0
        assert start.minute == 0
        assert start.second == 0

    def test_yesterday(self):
        start, end = parse_time_range("yesterday")
        now = datetime.now(timezone.utc)
        yesterday_date = (now - timedelta(days=1)).date()
        assert start.date() == yesterday_date
        assert start.hour == 0

    def test_iso_start_and_end(self):
        start, end = parse_time_range("2026-03-20T00:00:00Z", "2026-03-21T00:00:00Z")
        assert start.year == 2026 and start.month == 3 and start.day == 20
        assert end.year == 2026 and end.month == 3 and end.day == 21

    def test_iso_date_only(self):
        start, end = parse_time_range("2026-03-01", "2026-03-02")
        assert start.day == 1
        assert end.day == 2

    def test_default_end_is_now(self):
        start, end = parse_time_range("last 1h")
        now = datetime.now(timezone.utc)
        assert abs((now - end).total_seconds()) < 5

    def test_explicit_end_now(self):
        start, end = parse_time_range("last 1h", "now")
        now = datetime.now(timezone.utc)
        assert abs((now - end).total_seconds()) < 5

    def test_returns_utc(self):
        start, end = parse_time_range("last 1h")
        assert start.tzinfo is not None
        assert end.tzinfo is not None

    def test_start_after_end_raises(self):
        with pytest.raises(ValueError, match="must be before"):
            parse_time_range("2026-03-21", "2026-03-20")

    def test_start_equals_end_raises(self):
        with pytest.raises(ValueError):
            parse_time_range("2026-03-20T12:00:00Z", "2026-03-20T12:00:00Z")


class TestToInfluxTs:

    def test_format(self):
        dt = datetime(2026, 3, 20, 6, 30, 0, tzinfo=timezone.utc)
        ts = to_influx_ts(dt)
        assert ts == "2026-03-20T06:30:00.000Z"

    def test_millisecond_precision(self):
        dt = datetime(2026, 1, 1, 0, 0, 0, 500000, tzinfo=timezone.utc)
        ts = to_influx_ts(dt)
        assert ts.endswith("Z")
        assert "." in ts
