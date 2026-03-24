"""
Resolves human-friendly time strings to UTC datetime objects.

Accepted formats:
  - "last Xm" / "last Xh" / "last Xd"  e.g. "last 8h", "last 30m"
  - "today"       → midnight UTC today to now
  - "yesterday"   → midnight to midnight UTC yesterday
  - ISO 8601      e.g. "2026-03-20T06:00:00Z", "2026-03-20"
  - "now"         → current UTC time (used as end)
"""

import re
from datetime import datetime, timedelta, timezone

from dateutil import parser as dateutil_parser


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _midnight_utc(d: datetime) -> datetime:
    return d.replace(hour=0, minute=0, second=0, microsecond=0)


def _parse_single(value: str) -> datetime:
    value = value.strip().lower()

    if value == "now":
        return _now()

    if value == "today":
        return _midnight_utc(_now())

    if value == "yesterday":
        return _midnight_utc(_now() - timedelta(days=1))

    m = re.fullmatch(r"last\s+(\d+)\s*([mhd])", value)
    if m:
        amount, unit = int(m.group(1)), m.group(2)
        delta = {
            "m": timedelta(minutes=amount),
            "h": timedelta(hours=amount),
            "d": timedelta(days=amount),
        }[unit]
        return _now() - delta

    # Fall back to dateutil for ISO strings
    dt = dateutil_parser.parse(value)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def parse_time_range(start: str, end: str = "now") -> tuple[datetime, datetime]:
    """
    Returns (start_dt, end_dt) as UTC-aware datetimes.
    Raises ValueError if start >= end.
    """
    start_dt = _parse_single(start)
    end_dt = _parse_single(end)

    if start_dt >= end_dt:
        raise ValueError(
            f"start ({start_dt.isoformat()}) must be before end ({end_dt.isoformat()})"
        )

    return start_dt, end_dt


def to_influx_ts(dt: datetime) -> str:
    """Format datetime as InfluxDB v3 SQL timestamp literal."""
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")
