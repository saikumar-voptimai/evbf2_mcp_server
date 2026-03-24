"""
SQL query builders for InfluxDB v3.

Key design:
  - Raw queries (no window):  SELECT * FROM measurement WHERE time >= ... AND time <= ...
    InfluxDB returns all columns — no need to list them individually.
  - Windowed/aggregated:      SELECT DATE_BIN(...), AVG(f1) AS f1, AVG(f2) AS f2, ...
    AVG(*) is not valid SQL, so field names must be provided explicitly for aggregation.

Timestamp format: timestamp '2026-03-20T00:00:00.000Z'  (millisecond precision)
"""

from datetime import datetime

from evonith_mcp.utils.time_utils import to_influx_ts

AGG_FUNCTIONS = {
    "mean": "AVG",
    "min": "MIN",
    "max": "MAX",
    "last": "LAST",
    "sum": "SUM",
}


def build_raw_query(
    measurement: str,
    start: datetime,
    end: datetime,
) -> str:
    """SELECT * query — returns all columns in the measurement."""
    start_ts = to_influx_ts(start)
    end_ts = to_influx_ts(end)
    return (
        f"SELECT *\n"
        f"FROM {measurement}\n"
        f"WHERE time >= timestamp '{start_ts}'\n"
        f"  AND time <= timestamp '{end_ts}'\n"
        f"ORDER BY time"
    )


def build_windowed_query(
    measurement: str,
    fields: list[str],
    start: datetime,
    end: datetime,
    window_period: str,
    agg_function: str = "mean",
) -> str:
    """
    Aggregated query using DATE_BIN. Requires explicit field names since AVG(*) is not valid.

    Args:
        fields: Column names to aggregate. Should come from measurements.yaml or user input.
    """
    start_ts = to_influx_ts(start)
    end_ts = to_influx_ts(end)
    interval = _parse_window_to_interval(window_period)
    sql_agg = AGG_FUNCTIONS.get(agg_function, "AVG")
    agg_cols = ",\n    ".join(f"{sql_agg}({f}) AS {f}" for f in fields)
    return (
        f"SELECT\n"
        f"    DATE_BIN(INTERVAL '{interval}', time, TIMESTAMP '1970-01-01T00:00:00Z') AS time,\n"
        f"    {agg_cols}\n"
        f"FROM {measurement}\n"
        f"WHERE time >= timestamp '{start_ts}'\n"
        f"  AND time <= timestamp '{end_ts}'\n"
        f"GROUP BY 1\n"
        f"ORDER BY 1"
    )


def build_offline_query(
    measurement: str,
    start: datetime,
    end: datetime,
) -> str:
    """SELECT * query for offline data."""
    return build_raw_query(measurement, start, end)


def build_latest_offline_query(
    measurement: str,
    limit: int = 1,
) -> str:
    """Return the most recent N records regardless of time window."""
    return (
        f"SELECT *\n"
        f"FROM {measurement}\n"
        f"ORDER BY time DESC\n"
        f"LIMIT {limit}"
    )


def _parse_window_to_interval(window: str) -> str:
    """Convert '5m' → '5 minutes', '1h' → '1 hour', '1d' → '1 day'."""
    window = window.strip().lower()
    units = {"s": "seconds", "m": "minutes", "h": "hours", "d": "days"}
    if window[-1] in units:
        return f"{window[:-1]} {units[window[-1]]}"
    raise ValueError(f"Unrecognised window: {window!r}. Use e.g. '5m', '1h', '1d'.")
