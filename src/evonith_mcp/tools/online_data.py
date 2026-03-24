"""
MCP tools for online (PLC-level, 10s cadence) data from bf2_evonith_raw.

Query strategy:
  - No window_period → SELECT * (all columns returned by InfluxDB, no need to list fields)
  - window_period set → SELECT DATE_BIN(...), AVG(f) AS f, ... (must name fields for aggregation)
    When window_period is set and no fields are specified, defaults to all fields from measurements.yaml.
"""

import pandas as pd

from evonith_mcp.config import settings
from evonith_mcp.influx.client import query_online
from evonith_mcp.influx.queries import build_raw_query, build_windowed_query
from evonith_mcp.utils.time_utils import parse_time_range


def _df_to_result(df: pd.DataFrame, start, end) -> dict:
    for col in df.select_dtypes(include=["datetime64[ns, UTC]", "datetime64[ns]"]).columns:
        df[col] = df[col].astype(str)
    return {
        "row_count": len(df),
        "columns": df.columns.tolist(),
        "time_range": {"start": start.isoformat(), "end": end.isoformat()},
        "data": df.to_dict(orient="records"),
    }


def _all_fields(measurement_name: str) -> list[str]:
    cfg = settings.load_measurements()["online"]["measurements"][measurement_name]
    return list(cfg["fields"].keys())


async def _fetch(
    measurement: str,
    start_str: str,
    end_str: str,
    window_period: str | None,
    agg_function: str,
    fields: list[str] | None,
) -> dict:
    start_dt, end_dt = parse_time_range(start_str, end_str)
    if window_period:
        # Aggregation requires explicit field names
        agg_fields = fields if fields else _all_fields(measurement)
        sql = build_windowed_query(measurement, agg_fields, start_dt, end_dt, window_period, agg_function)
    else:
        sql = build_raw_query(measurement, start_dt, end_dt)
    df = await query_online(sql)
    return _df_to_result(df, start_dt, end_dt)


async def get_process_parameters(
    start: str,
    end: str = "now",
    window_period: str | None = None,
    agg_function: str = "mean",
    tags: list[str] | None = None,
) -> dict:
    """
    Fetch process_params measurement (blast volume/pressure/temp, gas composition,
    permeability, RAFT, eta-CO, tuyere velocity, runner temps).

    Args:
        start:         Start time: "last 8h", "last 30m", "today", ISO string.
        end:           End time. Defaults to "now".
        window_period: Downsampling window ("5m", "1h"). Strongly recommended for
                       ranges > 1h to avoid thousands of 10s rows.
        agg_function:  mean | min | max | last | sum. Applied when window_period is set.
        tags:          Only used when window_period is set — fields to aggregate.
                       If omitted, all fields in the measurement are aggregated.
    """
    return await _fetch("process_params", start, end, window_period, agg_function, tags)


async def get_temperature_profile(
    start: str,
    end: str = "now",
    window_period: str | None = None,
    agg_function: str = "mean",
    height_levels: list[int] | None = None,
) -> dict:
    """
    Fetch temperature_profile measurement.
    Available height levels (mm): 4373, 5411, 5757, 6103, 6795, 7565, 8335, 9105, 12975, 15162, 18660.

    Args:
        start:         Start time.
        end:           End time. Defaults to "now".
        window_period: Downsampling window.
        agg_function:  Aggregation for windowed queries.
        height_levels: When window_period is set, filter aggregation to specific height levels.
                       E.g. [7565, 8335]. If omitted, all levels are aggregated.
    """
    fields = None
    if window_period and height_levels:
        all_f = _all_fields("temperature_profile")
        fields = [f for f in all_f if any(f.startswith(f"temp_{h}_") for h in height_levels)]

    return await _fetch("temperature_profile", start, end, window_period, agg_function, fields)


async def get_heat_loads(
    start: str,
    end: str = "now",
    window_period: str | None = None,
    agg_function: str = "mean",
    include_delta_t_summaries: bool = False,
) -> dict:
    """
    Fetch heatload_delta_t measurement (heat loads by row/quadrant + avg delta-T summaries).

    Args:
        start:                     Start time.
        end:                       End time.
        window_period:             Downsampling window.
        agg_function:              Aggregation for windowed queries.
        include_delta_t_summaries: When window_period is set, False returns only heat_load_*
                                   fields in aggregation; True includes delta_t_avg_* fields too.
                                   Has no effect on raw (non-windowed) queries — all columns returned.
    """
    fields = None
    if window_period and not include_delta_t_summaries:
        all_f = _all_fields("heatload_delta_t")
        fields = [f for f in all_f if f.startswith("heat_load_")]

    return await _fetch("heatload_delta_t", start, end, window_period, agg_function, fields)


async def get_delta_t(
    start: str,
    end: str = "now",
    window_period: str | None = None,
    agg_function: str = "mean",
    rows: list[int] | None = None,
) -> dict:
    """
    Fetch individual stave delta-T readings from the delta_t measurement.
    Rows 6-8: individual staves (1-32). Rows 9-10: paired staves (1-2, 3-4, ...).

    Args:
        start:         Start time.
        end:           End time.
        window_period: Downsampling window.
        agg_function:  Aggregation for windowed queries.
        rows:          When window_period is set, filter aggregation to specific rows.
                       E.g. [6, 7]. If omitted, all rows are aggregated.
    """
    fields = None
    if window_period and rows:
        all_f = _all_fields("delta_t")
        fields = [f for f in all_f if any(f"_r{r}_" in f for r in rows)]

    return await _fetch("delta_t", start, end, window_period, agg_function, fields)


async def get_cooling_water(
    start: str,
    end: str = "now",
    window_period: str | None = None,
    agg_function: str = "mean",
) -> dict:
    """
    Fetch cooling_water measurement (flows, pressures, temperatures by zone:
    bosh_belly, bottom, hearth, lower_stack, upper_shaft, tuyere_nose, mains).
    """
    return await _fetch("cooling_water", start, end, window_period, agg_function, None)


async def get_miscellaneous(
    start: str,
    end: str = "now",
    window_period: str | None = None,
    agg_function: str = "mean",
) -> dict:
    """
    Fetch miscellaneous measurement: stock rod level/position, skip car trips per hour,
    flare stack pressure, coal flow switches (1-18) for PCI tuyeres.
    """
    return await _fetch("miscellaneous", start, end, window_period, agg_function, None)


async def list_online_tags() -> dict:
    """
    Return all available online measurements with field names and descriptions.
    Call this first to discover available tags before querying data.
    """
    m = settings.load_measurements()
    result = {}
    for name, cfg in m["online"]["measurements"].items():
        result[name] = {
            "description": cfg.get("description", ""),
            "field_count": len(cfg.get("fields", {})),
            "fields": cfg.get("fields", {}),
        }
    return {"database": m["online"]["database"], "measurements": result}
