"""Unit tests for plot code generation — no InfluxDB required."""

import pandas as pd
import pytest

from evonith_mcp.tools.plot_gen import (
    generate_correlation_scatter,
    generate_profile_plot,
    generate_shift_comparison,
    generate_trend_plot,
)
from evonith_mcp.utils.sanitizer import validate_plot_code


def _exec_with_df(code: str, df: pd.DataFrame) -> dict:
    """Execute generated plot code with a test DataFrame, return the namespace."""
    namespace = {"df": df}
    exec(code, namespace)  # noqa: S102
    return namespace


def _make_ts_df() -> pd.DataFrame:
    return pd.DataFrame({
        "time": pd.date_range("2026-03-20", periods=5, freq="1h").astype(str),
        "co_pct": [22.0, 22.5, 23.0, 22.8, 23.2],
        "co2_pct": [18.0, 18.5, 19.0, 18.8, 19.2],
    })


def _make_profile_df() -> pd.DataFrame:
    return pd.DataFrame({
        "height_mm": [4373, 5411, 5757, 6103, 6795],
        "temperature": [250, 300, 320, 350, 400],
    })


def _make_scatter_df() -> pd.DataFrame:
    return pd.DataFrame({
        "blast_vol": [100000, 105000, 110000, 108000, 112000],
        "coke_rate": [540, 545, 535, 538, 532],
    })


def _make_shift_df() -> pd.DataFrame:
    return pd.DataFrame({
        "shift": ["A", "A", "B", "B", "C", "C"],
        "coke_rate": [540, 545, 535, 538, 550, 542],
    })


class TestGenerateTrendPlot:

    def test_returns_code_key(self):
        r = generate_trend_plot("time", ["co_pct"], "Gas Trend")
        assert "code" in r

    def test_code_is_string(self):
        r = generate_trend_plot("time", ["co_pct"], "Gas Trend")
        assert isinstance(r["code"], str)

    def test_code_passes_safety_check(self):
        r = generate_trend_plot("time", ["co_pct", "co2_pct"], "Gas Trend")
        valid, msg = validate_plot_code(r["code"])
        assert valid, msg

    def test_code_executes_and_produces_fig(self):
        r = generate_trend_plot("time", ["co_pct", "co2_pct"], "Gas Trend")
        ns = _exec_with_df(r["code"], _make_ts_df())
        assert "fig" in ns

    def test_multiple_y_cols(self):
        r = generate_trend_plot("time", ["co_pct", "co2_pct", "h2_pct"], "All Gases")
        assert "co_pct" in r["code"]
        assert "co2_pct" in r["code"]
        assert "h2_pct" in r["code"]

    def test_title_in_code(self):
        r = generate_trend_plot("time", ["co_pct"], "My Custom Title")
        assert "My Custom Title" in r["code"]

    def test_axis_labels_in_code(self):
        r = generate_trend_plot("time", ["co_pct"], "Test", y_axis_label="CO (%)", x_axis_label="Timestamp")
        assert "CO (%)" in r["code"]
        assert "Timestamp" in r["code"]


class TestGenerateProfilePlot:

    def test_returns_code(self):
        r = generate_profile_plot("height_mm", "temperature", "Temperature Profile")
        assert "code" in r

    def test_code_passes_safety_check(self):
        r = generate_profile_plot("height_mm", "temperature", "Profile")
        valid, msg = validate_plot_code(r["code"])
        assert valid, msg

    def test_code_executes(self):
        r = generate_profile_plot("height_mm", "temperature", "Profile")
        ns = _exec_with_df(r["code"], _make_profile_df())
        assert "fig" in ns

    def test_orientation_h(self):
        r = generate_profile_plot("height_mm", "temperature", "Profile", orientation="h")
        assert '"h"' in r["code"] or "'h'" in r["code"]


class TestGenerateCorrelationScatter:

    def test_returns_code(self):
        r = generate_correlation_scatter("blast_vol", "coke_rate", "Blast vs Coke Rate")
        assert "code" in r

    def test_code_passes_safety_check(self):
        r = generate_correlation_scatter("blast_vol", "coke_rate", "Test")
        valid, msg = validate_plot_code(r["code"])
        assert valid, msg

    def test_trendline_true_uses_px(self):
        r = generate_correlation_scatter("blast_vol", "coke_rate", "Test", trendline=True)
        assert "plotly.express" in r["code"] or "import plotly.express" in r["code"]

    def test_trendline_false_uses_go(self):
        r = generate_correlation_scatter("blast_vol", "coke_rate", "Test", trendline=False)
        assert "plotly.graph_objects" in r["code"]

    def test_code_executes(self):
        r = generate_correlation_scatter("blast_vol", "coke_rate", "Test", trendline=False)
        ns = _exec_with_df(r["code"], _make_scatter_df())
        assert "fig" in ns


class TestGenerateShiftComparison:

    def test_returns_code(self):
        r = generate_shift_comparison("coke_rate", "shift", "Coke Rate by Shift")
        assert "code" in r

    def test_code_passes_safety_check(self):
        r = generate_shift_comparison("coke_rate", "shift", "Shift Compare")
        valid, msg = validate_plot_code(r["code"])
        assert valid, msg

    def test_box_chart_type(self):
        r = generate_shift_comparison("coke_rate", "shift", "Test", chart_type="box")
        assert "box" in r["code"].lower() or "px.box" in r["code"]

    def test_bar_chart_type(self):
        r = generate_shift_comparison("coke_rate", "shift", "Test", chart_type="bar")
        assert "bar" in r["code"].lower()

    def test_code_executes_box(self):
        r = generate_shift_comparison("coke_rate", "shift", "Test", chart_type="box")
        ns = _exec_with_df(r["code"], _make_shift_df())
        assert "fig" in ns

    def test_code_executes_bar(self):
        r = generate_shift_comparison("coke_rate", "shift", "Test", chart_type="bar")
        ns = _exec_with_df(r["code"], _make_shift_df())
        assert "fig" in ns


class TestSpecialCharacterHandling:
    """Ensure user-supplied strings are safely escaped in generated code."""

    def test_title_with_quotes(self):
        r = generate_trend_plot("time", ["co_pct"], "It's a \"test\"")
        valid, msg = validate_plot_code(r["code"])
        assert valid, msg

    def test_column_with_special_chars(self):
        r = generate_trend_plot("time", ["sinter_sp_02_pct_fe_t"], "Sinter Fe(T)")
        valid, msg = validate_plot_code(r["code"])
        assert valid, msg
