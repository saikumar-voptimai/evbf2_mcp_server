"""
Evonith MCP Server — SSE over HTTP transport with bearer token auth.

Endpoints:
  GET  /sse       — MCP client subscribes here
  POST /messages  — MCP client sends tool calls here
  GET  /health    — unauthenticated health check

Authentication:
  All /sse and /messages requests must include:
    Authorization: Bearer <MCP_API_KEY>
"""

import json
import logging

import uvicorn
from mcp.server import Server
from mcp.server.sse import SseServerTransport
from mcp.types import TextContent, Tool
from starlette.applications import Starlette
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse, Response
from starlette.routing import Mount, Route

from evonith_mcp.config import settings
from evonith_mcp.tools import offline_data, online_data, plot_gen

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
)
logger = logging.getLogger("evonith_mcp")

server = Server("evonith-mcp")
sse_transport = SseServerTransport("/messages")

# ---------------------------------------------------------------------------
# Tool registry
# ---------------------------------------------------------------------------

_STR = {"type": "string"}
_STR_DEFAULT_NOW = {"type": "string", "default": "now"}
_WINDOW = {"type": "string", "description": "Downsampling window e.g. '1m', '5m', '1h'. Omit for raw 10s data."}
_AGG = {"type": "string", "enum": ["mean", "min", "max", "last", "sum"], "default": "mean"}
_FIELDS_OPT = {"type": "array", "items": {"type": "string"}, "description": "Specific fields. If omitted, returns all."}
_START_DESC = "Start time: 'last 8h', 'last 30m', 'today', 'yesterday', ISO string."

TOOLS: list[Tool] = [

    # -----------------------------------------------------------------------
    # ONLINE DATA
    # -----------------------------------------------------------------------
    Tool(
        name="list_online_tags",
        description=(
            "List all available online (PLC) measurements with their field names and descriptions. "
            "Always call this first to discover available tags before querying data."
        ),
        inputSchema={"type": "object", "properties": {}},
    ),
    Tool(
        name="get_process_parameters",
        description=(
            "Fetch blast furnace process parameters: blast volume/pressure/temp, top pressure/temp, "
            "gas analysis (CO/CO2/H2), permeability, RAFT, eta-CO, tuyere velocity, runner temps. "
            "Use window_period to downsample — strongly recommended for ranges > 1h."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "tags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Field names. Use list_online_tags to discover. "
                                   "Examples: ['hot_blast_vol_nm3h', 'body_etaco', 'top_press_avg']",
                },
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
                "window_period": _WINDOW,
                "agg_function": _AGG,
            },
            "required": ["tags", "start"],
        },
    ),
    Tool(
        name="get_temperature_profile",
        description=(
            "Fetch furnace body thermocouple readings by height level and circumferential position. "
            "Height levels (mm): 4373, 5411, 5757, 6103, 6795, 7565, 8335, 9105, 12975, 15162, 18660."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
                "window_period": _WINDOW,
                "agg_function": _AGG,
                "height_levels": {
                    "type": "array",
                    "items": {"type": "integer"},
                    "description": "Filter by height level(s) in mm. E.g. [7565, 8335]. If omitted, all levels returned.",
                },
                "fields": _FIELDS_OPT,
            },
            "required": ["start"],
        },
    ),
    Tool(
        name="get_heat_loads",
        description=(
            "Fetch stave cooling heat loads from the heatload_delta_t measurement. "
            "Returns heat loads by row (6-10) and quadrant (Q1-Q4, each covering 8 staves). "
            "Optionally includes average delta-T summaries per row/quadrant."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
                "window_period": _WINDOW,
                "agg_function": _AGG,
                "include_delta_t_summaries": {
                    "type": "boolean",
                    "description": "If true, also returns avg delta-T per row and quadrant.",
                    "default": False,
                },
            },
            "required": ["start"],
        },
    ),
    Tool(
        name="get_delta_t",
        description=(
            "Fetch individual stave delta-T readings. Row 6, 7, 8 have individual staves (1-32). "
            "Rows 9-10 have paired stave readings. Use rows parameter to filter by row number."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
                "window_period": _WINDOW,
                "agg_function": _AGG,
                "rows": {
                    "type": "array",
                    "items": {"type": "integer"},
                    "description": "Filter to specific rows. Example: [6, 7]. If omitted, all rows returned.",
                },
                "fields": _FIELDS_OPT,
            },
            "required": ["start"],
        },
    ),
    Tool(
        name="get_cooling_water",
        description=(
            "Fetch cooling water flows, pressures, and temperatures by zone: "
            "bosh_belly, bottom, hearth, lower_stack, upper_shaft, tuyere_nose, mains."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
                "window_period": _WINDOW,
                "agg_function": _AGG,
                "fields": _FIELDS_OPT,
            },
            "required": ["start"],
        },
    ),
    Tool(
        name="get_miscellaneous",
        description=(
            "Fetch miscellaneous BF signals: stock rod level/position, skip car trips per hour, "
            "flare stack pressure, coal flow switches (1-18) for PCI tuyeres."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
                "window_period": _WINDOW,
                "agg_function": _AGG,
                "fields": _FIELDS_OPT,
            },
            "required": ["start"],
        },
    ),

    # -----------------------------------------------------------------------
    # OFFLINE DATA
    # -----------------------------------------------------------------------
    Tool(
        name="list_offline_datasets",
        description="List all available offline datasets with field names and descriptions.",
        inputSchema={"type": "object", "properties": {}},
    ),
    Tool(
        name="get_raw_material_composition",
        description=(
            "Fetch raw material assay results (rm_updated_data, shift-wise). "
            "Wide flat table — one row per shift with all material chemistries. "
            "Use material_type to filter to a specific material's columns. "
            "Materials: coke, dolomite, limestone, lloyds_pellet, nutcoke, pci, "
            "pellet_1, quartz, sinter, ore_1 .. ore_11."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
                "material_type": {
                    "type": "string",
                    "description": (
                        "Filter to a specific material. "
                        "Options: coke, dolomite, limestone, lloyds_pellet, nutcoke, pci, "
                        "pellet_1, quartz, sinter, ore_1, ore_2, ore_3, ore_4, ore_5, "
                        "ore_6, ore_7, ore_9, ore_10, ore_11. "
                        "If omitted, all material columns are returned (very wide)."
                    ),
                },
            },
            "required": ["start"],
        },
    ),
    Tool(
        name="get_daily_production_report",
        description=(
            "Fetch Daily Production Report (dpr_data). Contains daily tonnages for each "
            "material charged (sinter, coke, pellets, CLO ores by vendor, fluxes, PCI) "
            "plus slag generation and coke metrics."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
            },
            "required": ["start"],
        },
    ),
    Tool(
        name="get_hotmetal_slag_analysis",
        description=(
            "Fetch hot metal and slag chemistry results per cast (hotmetal_slag_updated_data). "
            "~12-13 samples per day. HM chemistry: Si, Mn, S, P, C, Ti, Fe. "
            "Slag chemistry: CaO, SiO2, Al2O3, MgO, FeO, MnO, TiO2, S, K2O, Na2O, basicity."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
                "data_type": {
                    "type": "string",
                    "enum": ["both", "hm", "slag"],
                    "description": "'both' returns all fields (default), 'hm' for hot metal only, 'slag' for slag only.",
                    "default": "both",
                },
            },
            "required": ["start"],
        },
    ),
    Tool(
        name="get_charge_report",
        description=(
            "Fetch hourly burden charge quantities (latest_charge_data). "
            "Weight (MT) of each material charged per hour: sinter, coke (on/off), "
            "pellets, fluxes, CLO ores by vendor, nut coke, PCI."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "start": {**_STR, "description": _START_DESC},
                "end": _STR_DEFAULT_NOW,
            },
            "required": ["start"],
        },
    ),
    Tool(
        name="get_latest_offline_reading",
        description=(
            "Return the most recent N records from any offline dataset, ignoring time windows. "
            "Use when you need the latest available values regardless of ingestion timing."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "dataset": {
                    "type": "string",
                    "enum": [
                        "rm_updated_data",
                        "dpr_data",
                        "hotmetal_slag_updated_data",
                        "latest_charge_data",
                    ],
                },
                "n": {"type": "integer", "description": "Number of most recent records.", "default": 1},
            },
            "required": ["dataset"],
        },
    ),

    # -----------------------------------------------------------------------
    # PLOT GENERATION
    # -----------------------------------------------------------------------
    Tool(
        name="generate_trend_plot",
        description=(
            "Generate safe, executable Plotly Python code for a multi-line time-series chart. "
            "The returned code uses a `df` variable — supply the DataFrame when calling exec()."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "x_col": {**_STR, "description": "Column for X axis (typically 'time')."},
                "y_cols": {"type": "array", "items": {"type": "string"}, "description": "Columns to plot as lines."},
                "title": _STR,
                "y_axis_label": {"type": "string", "default": "Value"},
                "x_axis_label": {"type": "string", "default": "Time"},
            },
            "required": ["x_col", "y_cols", "title"],
        },
    ),
    Tool(
        name="generate_profile_plot",
        description="Generate Plotly code for a furnace profile chart (value vs height/zone).",
        inputSchema={
            "type": "object",
            "properties": {
                "x_col": _STR,
                "y_col": _STR,
                "title": _STR,
                "x_axis_label": {"type": "string", "default": "Level / Zone"},
                "y_axis_label": {"type": "string", "default": "Value"},
                "orientation": {"type": "string", "enum": ["v", "h"], "default": "v"},
            },
            "required": ["x_col", "y_col", "title"],
        },
    ),
    Tool(
        name="generate_correlation_scatter",
        description="Generate Plotly code for a scatter/correlation chart between two process variables.",
        inputSchema={
            "type": "object",
            "properties": {
                "x_col": _STR,
                "y_col": _STR,
                "title": _STR,
                "color_col": {**_STR, "description": "Optional column to color points by."},
                "x_axis_label": _STR,
                "y_axis_label": _STR,
                "trendline": {"type": "boolean", "default": True},
            },
            "required": ["x_col", "y_col", "title"],
        },
    ),
    Tool(
        name="generate_shift_comparison",
        description="Generate Plotly code for comparing a KPI across shifts, days, or material types.",
        inputSchema={
            "type": "object",
            "properties": {
                "value_col": {**_STR, "description": "Numeric KPI column."},
                "group_col": {**_STR, "description": "Grouping column (e.g. 'shift', 'date')."},
                "title": _STR,
                "chart_type": {"type": "string", "enum": ["box", "bar"], "default": "box"},
                "y_axis_label": _STR,
            },
            "required": ["value_col", "group_col", "title"],
        },
    ),
]


# ---------------------------------------------------------------------------
# Tool dispatch
# ---------------------------------------------------------------------------

async def _dispatch(name: str, arguments: dict):
    import asyncio
    handlers = {
        # Online
        "list_online_tags": online_data.list_online_tags,
        "get_process_parameters": online_data.get_process_parameters,
        "get_temperature_profile": online_data.get_temperature_profile,
        "get_heat_loads": online_data.get_heat_loads,
        "get_delta_t": online_data.get_delta_t,
        "get_cooling_water": online_data.get_cooling_water,
        "get_miscellaneous": online_data.get_miscellaneous,
        # Offline
        "list_offline_datasets": offline_data.list_offline_datasets,
        "get_raw_material_composition": offline_data.get_raw_material_composition,
        "get_daily_production_report": offline_data.get_daily_production_report,
        "get_hotmetal_slag_analysis": offline_data.get_hotmetal_slag_analysis,
        "get_charge_report": offline_data.get_charge_report,
        "get_latest_offline_reading": offline_data.get_latest_offline_reading,
        # Plot generation
        "generate_trend_plot": plot_gen.generate_trend_plot,
        "generate_profile_plot": plot_gen.generate_profile_plot,
        "generate_correlation_scatter": plot_gen.generate_correlation_scatter,
        "generate_shift_comparison": plot_gen.generate_shift_comparison,
    }

    if name not in handlers:
        raise ValueError(f"Unknown tool: {name!r}")

    handler = handlers[name]
    if asyncio.iscoroutinefunction(handler):
        return await handler(**arguments)
    return handler(**arguments)


# ---------------------------------------------------------------------------
# MCP protocol handlers
# ---------------------------------------------------------------------------

@server.list_tools()
async def list_tools():
    return TOOLS


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    logger.info("Tool call: %s  args=%s", name, list(arguments.keys()))
    try:
        result = await _dispatch(name, arguments)
        return [TextContent(type="text", text=json.dumps(result, default=str))]
    except Exception as exc:
        logger.exception("Tool %s failed", name)
        return [TextContent(type="text", text=json.dumps({"error": str(exc)}))]


# ---------------------------------------------------------------------------
# SSE + auth middleware
# ---------------------------------------------------------------------------

async def handle_sse(request: Request):
    async with sse_transport.connect_sse(
        request.scope, request.receive, request._send
    ) as streams:
        await server.run(
            streams[0],
            streams[1],
            server.create_initialization_options(),
        )


async def health(request: Request) -> Response:
    return JSONResponse({"status": "ok", "server": "evonith-mcp"})


class BearerAuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.url.path == "/health":
            return await call_next(request)
        auth = request.headers.get("Authorization", "")
        if not auth.startswith("Bearer ") or auth[len("Bearer "):] != settings.mcp_api_key:
            return Response("Unauthorized", status_code=401)
        return await call_next(request)


app = Starlette(
    routes=[
        Route("/sse", endpoint=handle_sse),
        Mount("/messages", app=sse_transport.handle_post_message),
        Route("/health", endpoint=health),
    ]
)
app.add_middleware(BearerAuthMiddleware)


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------

def main():
    logger.info("Starting Evonith MCP server on %s:%s", settings.mcp_host, settings.mcp_port)
    uvicorn.run(app, host=settings.mcp_host, port=settings.mcp_port, log_level="info")


if __name__ == "__main__":
    main()
