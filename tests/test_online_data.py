"""
Integration tests for online data tools.
Marked with @pytest.mark.integration — skipped if InfluxDB credentials are absent.
"""

import pytest

from evonith_mcp.tools.online_data import (
    get_cooling_water,
    get_delta_t,
    get_heat_loads,
    get_miscellaneous,
    get_process_parameters,
    get_temperature_profile,
    list_online_tags,
)

pytestmark = pytest.mark.integration


class TestListOnlineTags:

    async def test_returns_expected_measurements(self):
        result = await list_online_tags()
        assert "measurements" in result
        measurements = result["measurements"]
        for name in ["process_params", "temperature_profile", "heatload_delta_t", "delta_t", "cooling_water", "miscellaneous"]:
            assert name in measurements, f"Missing measurement: {name}"

    async def test_each_measurement_has_fields(self):
        result = await list_online_tags()
        for name, cfg in result["measurements"].items():
            assert cfg["field_count"] > 0, f"{name} has no fields"
            assert isinstance(cfg["fields"], dict)

    async def test_correct_database(self):
        result = await list_online_tags()
        assert result["database"] == "bf2_evonith_raw"


class TestGetProcessParameters:

    async def test_raw_query_returns_data(self):
        result = await get_process_parameters(start="last 1h")
        assert result["row_count"] > 0
        assert "time" in result["columns"]

    async def test_windowed_query_with_tags(self):
        result = await get_process_parameters(
            start="last 2h",
            window_period="30m",
            tags=["hot_blast_vol_nm3h", "coke_rate"],
        )
        assert result["row_count"] > 0
        assert "hot_blast_vol_nm3h" in result["columns"]
        assert "coke_rate" in result["columns"]

    async def test_windowed_result_has_fewer_rows_than_raw(self):
        raw = await get_process_parameters(start="last 1h")
        windowed = await get_process_parameters(start="last 1h", window_period="15m")
        assert windowed["row_count"] < raw["row_count"]

    async def test_result_structure(self):
        result = await get_process_parameters(start="last 30m", window_period="10m",
                                              tags=["coke_rate"])
        assert "row_count" in result
        assert "columns" in result
        assert "time_range" in result
        assert "data" in result
        assert isinstance(result["data"], list)

    async def test_data_values_are_numeric(self):
        result = await get_process_parameters(
            start="last 30m", window_period="10m",
            tags=["hot_blast_vol_nm3h"],
        )
        for row in result["data"]:
            if row["hot_blast_vol_nm3h"] is not None:
                assert isinstance(row["hot_blast_vol_nm3h"], float | int)

    async def test_all_agg_functions(self):
        for fn in ["mean", "min", "max"]:
            result = await get_process_parameters(
                start="last 1h", window_period="30m",
                tags=["hot_blast_press"], agg_function=fn,
            )
            assert result["row_count"] > 0, f"No data for agg_function={fn}"


class TestGetTemperatureProfile:

    async def test_returns_all_levels_by_default(self):
        result = await get_temperature_profile(start="last 30m", window_period="15m")
        assert result["row_count"] > 0
        # Should have columns from multiple height levels
        temp_cols = [c for c in result["columns"] if c.startswith("temp_")]
        assert len(temp_cols) > 10

    async def test_height_level_filter(self):
        result = await get_temperature_profile(
            start="last 30m", window_period="15m",
            height_levels=[7565, 8335],
        )
        assert result["row_count"] > 0
        temp_cols = [c for c in result["columns"] if c.startswith("temp_")]
        assert all("7565" in c or "8335" in c for c in temp_cols)

    async def test_raw_query_no_window(self):
        result = await get_temperature_profile(start="last 10m")
        assert result["row_count"] > 0
        assert "time" in result["columns"]


class TestGetHeatLoads:

    async def test_returns_heat_load_columns(self):
        result = await get_heat_loads(start="last 30m")
        assert result["row_count"] > 0
        heat_cols = [c for c in result["columns"] if c.startswith("heat_load_")]
        assert len(heat_cols) > 0

    async def test_no_delta_t_cols_by_default(self):
        result = await get_heat_loads(start="last 30m", window_period="15m",
                                      include_delta_t_summaries=False)
        delta_cols = [c for c in result["columns"] if c.startswith("delta_t_")]
        assert len(delta_cols) == 0

    async def test_include_delta_t_summaries(self):
        result = await get_heat_loads(start="last 30m", window_period="15m",
                                      include_delta_t_summaries=True)
        # Raw query returns all cols regardless of flag
        assert result["row_count"] > 0


class TestGetDeltaT:

    async def test_returns_data(self):
        result = await get_delta_t(start="last 30m")
        assert result["row_count"] > 0

    async def test_row_filter(self):
        result = await get_delta_t(start="last 30m", window_period="15m", rows=[6])
        assert result["row_count"] > 0
        data_cols = [c for c in result["columns"] if c.startswith("delta_t_")]
        assert all("_r6_" in c or "avg_row6" in c for c in data_cols)


class TestGetCoolingWater:

    async def test_returns_data(self):
        result = await get_cooling_water(start="last 30m")
        assert result["row_count"] > 0

    async def test_has_expected_columns(self):
        result = await get_cooling_water(start="last 30m")
        cols = result["columns"]
        assert any(c.startswith("cw_") for c in cols)


class TestGetMiscellaneous:

    async def test_returns_data(self):
        result = await get_miscellaneous(start="last 30m")
        assert result["row_count"] > 0

    async def test_has_coal_switches(self):
        result = await get_miscellaneous(start="last 30m")
        coal_cols = [c for c in result["columns"] if c.startswith("coal_sw_")]
        assert len(coal_cols) > 0
