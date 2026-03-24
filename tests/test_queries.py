"""Unit tests for SQL query builders — no InfluxDB required."""

from datetime import datetime, timezone

import pytest

from evonith_mcp.influx.queries import (
    build_latest_offline_query,
    build_offline_query,
    build_raw_query,
    build_windowed_query,
    _parse_window_to_interval,
)

START = datetime(2026, 3, 20, 0, 0, 0, tzinfo=timezone.utc)
END = datetime(2026, 3, 21, 0, 0, 0, tzinfo=timezone.utc)


class TestBuildRawQuery:

    def test_select_star(self):
        sql = build_raw_query("process_params", START, END)
        assert "SELECT *" in sql

    def test_measurement_name(self):
        sql = build_raw_query("process_params", START, END)
        assert "FROM process_params" in sql

    def test_timestamp_literals(self):
        sql = build_raw_query("process_params", START, END)
        assert "timestamp '2026-03-20T00:00:00.000Z'" in sql
        assert "timestamp '2026-03-21T00:00:00.000Z'" in sql

    def test_order_by_time(self):
        sql = build_raw_query("process_params", START, END)
        assert "ORDER BY time" in sql

    def test_where_clause_operators(self):
        sql = build_raw_query("process_params", START, END)
        assert ">=" in sql
        assert "<=" in sql


class TestBuildWindowedQuery:

    def test_date_bin_present(self):
        sql = build_windowed_query("process_params", ["co_pct"], START, END, "5m")
        assert "DATE_BIN" in sql

    def test_avg_function(self):
        sql = build_windowed_query("process_params", ["co_pct", "co2_pct"], START, END, "5m")
        assert "AVG(co_pct) AS co_pct" in sql
        assert "AVG(co2_pct) AS co2_pct" in sql

    def test_min_function(self):
        sql = build_windowed_query("process_params", ["hot_blast_press"], START, END, "1h", "min")
        assert "MIN(hot_blast_press)" in sql

    def test_max_function(self):
        sql = build_windowed_query("process_params", ["hot_blast_press"], START, END, "1h", "max")
        assert "MAX(hot_blast_press)" in sql

    def test_group_by(self):
        sql = build_windowed_query("process_params", ["co_pct"], START, END, "5m")
        assert "GROUP BY 1" in sql

    def test_interval_minutes(self):
        sql = build_windowed_query("process_params", ["co_pct"], START, END, "5m")
        assert "5 minutes" in sql

    def test_interval_hours(self):
        sql = build_windowed_query("process_params", ["co_pct"], START, END, "1h")
        assert "1 hours" in sql

    def test_multiple_fields(self):
        fields = ["co_pct", "co2_pct", "h2_pct"]
        sql = build_windowed_query("process_params", fields, START, END, "10m")
        for f in fields:
            assert f in sql


class TestBuildOfflineQuery:

    def test_select_star(self):
        sql = build_offline_query("dpr_data", START, END)
        assert "SELECT *" in sql

    def test_measurement_name(self):
        sql = build_offline_query("dpr_data", START, END)
        assert "FROM dpr_data" in sql


class TestBuildLatestOfflineQuery:

    def test_order_by_desc(self):
        sql = build_latest_offline_query("dpr_data", limit=1)
        assert "ORDER BY time DESC" in sql

    def test_limit(self):
        sql = build_latest_offline_query("dpr_data", limit=5)
        assert "LIMIT 5" in sql

    def test_select_star(self):
        sql = build_latest_offline_query("dpr_data")
        assert "SELECT *" in sql


class TestParseWindowToInterval:

    @pytest.mark.parametrize("window,expected", [
        ("5m", "5 minutes"),
        ("30m", "30 minutes"),
        ("1h", "1 hours"),
        ("8h", "8 hours"),
        ("1d", "1 days"),
        ("7d", "7 days"),
        ("30s", "30 seconds"),
    ])
    def test_known_windows(self, window, expected):
        assert _parse_window_to_interval(window) == expected

    def test_invalid_window_raises(self):
        with pytest.raises(ValueError):
            _parse_window_to_interval("5x")
