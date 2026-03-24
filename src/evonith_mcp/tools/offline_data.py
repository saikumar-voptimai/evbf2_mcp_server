"""
MCP tools for offline (batch-ingested) data from bf2_evonith_offline_utc.

Query strategy: all offline queries use SELECT * — InfluxDB returns all columns.
Post-query column filtering (e.g. by material prefix) is done in pandas.

NOTE: The InfluxDB `time` column is the ingestion timestamp (when the Excel was
processed and pushed). It does NOT reflect when the physical sample was taken.
"""

import pandas as pd

from evonith_mcp.config import settings
from evonith_mcp.influx.client import query_offline
from evonith_mcp.influx.queries import build_latest_offline_query, build_offline_query
from evonith_mcp.utils.time_utils import parse_time_range


def _df_to_result(df: pd.DataFrame, start=None, end=None, extra: dict | None = None) -> dict:
    for col in df.select_dtypes(include=["datetime64[ns, UTC]", "datetime64[ns]"]).columns:
        df[col] = df[col].astype(str)
    result = {
        "row_count": len(df),
        "columns": df.columns.tolist(),
        "data": df.to_dict(orient="records"),
    }
    if start and end:
        result["time_range"] = {"start": start.isoformat(), "end": end.isoformat()}
    if extra:
        result.update(extra)
    return result


def _get_cfg(measurement_key: str) -> dict:
    return settings.load_measurements()["offline"]["measurements"][measurement_key]


async def get_raw_material_composition(
    start: str,
    end: str = "now",
    material_type: str | None = None,
) -> dict:
    """
    Fetch raw material assay results (rm_updated_data, shift-wise).
    Wide flat table — one row per shift with all material chemistries.

    All columns are fetched from InfluxDB (SELECT *), then filtered in pandas
    if material_type is specified.

    Args:
        start:         Start of time range.
        end:           End of time range. Defaults to "now".
        material_type: Filter to a specific material's columns after fetching.
                       Options: coke, dolomite, limestone, lloyds_pellet, nutcoke,
                                pci, pellet_1, quartz, sinter, ore_1 .. ore_11
                       If None, all columns are returned.
    """
    cfg = _get_cfg("rm_updated_data")
    start_dt, end_dt = parse_time_range(start, end)
    sql = build_offline_query("rm_updated_data", start_dt, end_dt)
    df = await query_offline(sql)

    if material_type:
        prefixes = cfg.get("material_prefixes", {}).get(material_type)
        if prefixes is None:
            return {
                "error": f"Unknown material_type '{material_type}'.",
                "available_materials": list(cfg.get("material_prefixes", {}).keys()),
            }
        # Keep time column + matching material columns
        keep = [c for c in df.columns if c == "time" or any(c.startswith(p) for p in prefixes)]
        df = df[keep]

    return _df_to_result(df, start_dt, end_dt, extra={"material_type": material_type})


async def get_daily_production_report(
    start: str,
    end: str = "now",
) -> dict:
    """
    Fetch Daily Production Report (dpr_data).
    Daily tonnages for each material charged plus slag generation.

    Args:
        start: Start date. Examples: "last 7d", "2026-03-01", "yesterday".
        end:   End date. Defaults to "now".
    """
    start_dt, end_dt = parse_time_range(start, end)
    sql = build_offline_query("dpr_data", start_dt, end_dt)
    df = await query_offline(sql)
    return _df_to_result(df, start_dt, end_dt)


async def get_hotmetal_slag_analysis(
    start: str,
    end: str = "now",
    data_type: str = "both",
) -> dict:
    """
    Fetch HM & slag chemistry per cast (hotmetal_slag_updated_data).
    ~12-13 samples per day. All data fetched with SELECT *, then filtered in pandas.

    Args:
        start:     Start of time range.
        end:       End of time range.
        data_type: "both" (default), "hm" (hot metal chemistry only), "slag" (slag only).
    """
    start_dt, end_dt = parse_time_range(start, end)
    sql = build_offline_query("hotmetal_slag_updated_data", start_dt, end_dt)
    df = await query_offline(sql)

    if data_type == "hm":
        keep = [c for c in df.columns if c in ("time", "cast_no_ladle_spec", "lab_sample_id", "hmt_gt_1480c")
                or c.startswith("chem_pct_")]
        df = df[[c for c in keep if c in df.columns]]
    elif data_type == "slag":
        keep = [c for c in df.columns if c in ("time", "cast_no_ladle_spec", "lab_sample_id")
                or c.startswith("slag_")]
        df = df[[c for c in keep if c in df.columns]]

    return _df_to_result(df, start_dt, end_dt, extra={"data_type": data_type})


async def get_charge_report(
    start: str,
    end: str = "now",
) -> dict:
    """
    Fetch hourly burden charge quantities (latest_charge_data).
    Weight (MT) of each material charged per hour.

    Args:
        start: Start of time range.
        end:   End of time range. Defaults to "now".
    """
    start_dt, end_dt = parse_time_range(start, end)
    sql = build_offline_query("latest_charge_data", start_dt, end_dt)
    df = await query_offline(sql)
    return _df_to_result(df, start_dt, end_dt)


async def get_latest_offline_reading(
    dataset: str,
    n: int = 1,
) -> dict:
    """
    Return the most recent N records from any offline dataset, ignoring time windows.

    Args:
        dataset: One of: rm_updated_data, dpr_data, hotmetal_slag_updated_data, latest_charge_data.
        n:       Number of most recent records (default 1).
    """
    m = settings.load_measurements()
    offline = m["offline"]["measurements"]

    if dataset not in offline:
        return {"error": f"Unknown dataset '{dataset}'.", "available": list(offline.keys())}

    sql = build_latest_offline_query(dataset, limit=n)
    df = await query_offline(sql)
    return _df_to_result(df, extra={"dataset": dataset, "n": n})


async def list_offline_datasets() -> dict:
    """
    Return all available offline datasets with descriptions and field names.
    """
    m = settings.load_measurements()
    result = {}
    for name, cfg in m["offline"]["measurements"].items():
        result[name] = {
            "description": cfg.get("description", ""),
            "field_count": len(cfg.get("fields", {})),
            "fields": cfg.get("fields", {}),
        }
    return {"database": m["offline"]["database"], "measurements": result}
