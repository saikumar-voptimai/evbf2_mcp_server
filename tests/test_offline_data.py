"""
Integration tests for offline data tools.
Marked with @pytest.mark.integration — skipped if InfluxDB credentials are absent.
"""

import pytest

from evonith_mcp.tools.offline_data import (
    get_charge_report,
    get_daily_production_report,
    get_hotmetal_slag_analysis,
    get_latest_offline_reading,
    get_raw_material_composition,
    list_offline_datasets,
)

pytestmark = pytest.mark.integration


class TestListOfflineDatasets:

    async def test_returns_expected_datasets(self):
        result = await list_offline_datasets()
        for name in ["rm_updated_data", "dpr_data", "hotmetal_slag_updated_data", "latest_charge_data"]:
            assert name in result["measurements"], f"Missing: {name}"

    async def test_each_dataset_has_fields(self):
        result = await list_offline_datasets()
        for name, cfg in result["measurements"].items():
            assert cfg["field_count"] > 0, f"{name} has no fields"

    async def test_correct_database(self):
        result = await list_offline_datasets()
        assert result["database"] == "bf2_evonith_offline_utc"


class TestGetLatestOfflineReading:
    """Test get_latest_offline_reading first — it is time-window-independent
    and always returns data if any records exist."""

    async def test_dpr_returns_one_row(self):
        result = await get_latest_offline_reading("dpr_data", n=1)
        assert result["row_count"] == 1
        assert "time" in result["columns"]

    async def test_dpr_returns_n_rows(self):
        result = await get_latest_offline_reading("dpr_data", n=3)
        assert result["row_count"] == 3

    async def test_rm_updated_data(self):
        result = await get_latest_offline_reading("rm_updated_data", n=1)
        assert result["row_count"] == 1

    async def test_hotmetal_slag(self):
        result = await get_latest_offline_reading("hotmetal_slag_updated_data", n=1)
        assert result["row_count"] == 1

    async def test_charge_data(self):
        result = await get_latest_offline_reading("latest_charge_data", n=1)
        assert result["row_count"] == 1

    async def test_unknown_dataset_returns_error(self):
        result = await get_latest_offline_reading("nonexistent_dataset")
        assert "error" in result
        assert "available" in result

    async def test_result_has_expected_keys(self):
        result = await get_latest_offline_reading("dpr_data")
        assert "row_count" in result
        assert "columns" in result
        assert "data" in result
        assert isinstance(result["data"], list)


class TestGetDailyProductionReport:

    async def test_returns_data_for_recent_period(self):
        # Use a wide range to ensure we catch at least one record
        result = await get_daily_production_report(start="last 30d")
        assert result["row_count"] > 0

    async def test_has_expected_columns(self):
        result = await get_daily_production_report(start="last 30d")
        for col in ["sinter_sp_02_mt", "coke_online_mt", "pci_mt"]:
            assert col in result["columns"], f"Missing column: {col}"

    async def test_result_structure(self):
        result = await get_daily_production_report(start="last 30d")
        assert "time_range" in result
        assert "row_count" in result
        assert "data" in result


class TestGetRawMaterialComposition:

    async def test_returns_data_all_materials(self):
        result = await get_raw_material_composition(start="last 30d")
        assert result["row_count"] > 0

    async def test_sinter_filter(self):
        result = await get_raw_material_composition(start="last 30d", material_type="sinter")
        assert result["row_count"] > 0
        data_cols = [c for c in result["columns"] if c != "time"]
        assert all(
            c.startswith("sinter_sp_02_") or c.startswith("sinter_ri_rdi_")
            for c in data_cols
        )

    async def test_coke_filter(self):
        result = await get_raw_material_composition(start="last 30d", material_type="coke")
        assert result["row_count"] > 0
        data_cols = [c for c in result["columns"] if c != "time"]
        assert all(c.startswith("coke_pct_") for c in data_cols)

    async def test_ore_filter(self):
        result = await get_raw_material_composition(start="last 30d", material_type="ore_1")
        assert result["row_count"] > 0
        data_cols = [c for c in result["columns"] if c != "time"]
        assert all(c.startswith("ore_1_pct_") for c in data_cols)

    async def test_invalid_material_returns_error(self):
        result = await get_raw_material_composition(start="last 30d", material_type="nonexistent")
        assert "error" in result
        assert "available_materials" in result

    async def test_filtered_has_fewer_columns_than_all(self):
        all_result = await get_raw_material_composition(start="last 7d")
        sinter_result = await get_raw_material_composition(start="last 7d", material_type="sinter")
        assert len(sinter_result["columns"]) < len(all_result["columns"])


class TestGetHotmetalSlagAnalysis:

    async def test_both_returns_hm_and_slag_cols(self):
        result = await get_hotmetal_slag_analysis(start="last 30d", data_type="both")
        cols = result["columns"]
        assert any(c.startswith("chem_pct_") for c in cols)
        assert any(c.startswith("slag_pct_") for c in cols)

    async def test_hm_filter(self):
        result = await get_hotmetal_slag_analysis(start="last 30d", data_type="hm")
        cols = result["columns"]
        assert any(c.startswith("chem_pct_") for c in cols)
        assert not any(c.startswith("slag_pct_") for c in cols)

    async def test_slag_filter(self):
        result = await get_hotmetal_slag_analysis(start="last 30d", data_type="slag")
        cols = result["columns"]
        assert any(c.startswith("slag_pct_") for c in cols)
        assert not any(c.startswith("chem_pct_") for c in cols)

    async def test_has_cast_identifier(self):
        result = await get_hotmetal_slag_analysis(start="last 30d", data_type="hm")
        assert "cast_no_ladle_spec" in result["columns"]


class TestGetChargeReport:

    async def test_returns_data(self):
        result = await get_charge_report(start="last 7d")
        assert result["row_count"] > 0

    async def test_has_key_burden_columns(self):
        result = await get_charge_report(start="last 7d")
        for col in ["sinter_mt", "coke_total_mt", "pci_mt"]:
            assert col in result["columns"], f"Missing column: {col}"

    async def test_hourly_granularity(self):
        # 7 days × 24 hours = ~168 records expected
        result = await get_charge_report(start="last 7d")
        assert result["row_count"] > 100
