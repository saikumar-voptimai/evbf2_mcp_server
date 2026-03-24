"""
InfluxDB v3 clients — one per database (online vs offline).

Uses Arrow Flight SQL (influxdb_client_3). Queries run in a thread
pool so they don't block the async MCP event loop.
"""

import asyncio
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
from influxdb_client_3 import InfluxDBClient3

try:
    from influxdb_client_3.utility.methods import flight_client_options
    _FLIGHT_OPTS_AVAILABLE = True
except ImportError:
    _FLIGHT_OPTS_AVAILABLE = False

from evonith_mcp.config import settings

_online_client: InfluxDBClient3 | None = None
_offline_client: InfluxDBClient3 | None = None
_executor = ThreadPoolExecutor(max_workers=4, thread_name_prefix="influx")


def _make_client(database: str, token: str) -> InfluxDBClient3:
    cert = settings.read_cert()
    kwargs = dict(
        host=settings.influx_host,
        database=database,
        org=settings.influx_org,
        token=token,
    )
    if cert and _FLIGHT_OPTS_AVAILABLE:
        kwargs["flight_client_options"] = flight_client_options(tls_root_certs=cert)
    return InfluxDBClient3(**kwargs)


def get_online_client() -> InfluxDBClient3:
    global _online_client
    if _online_client is None:
        _online_client = _make_client(settings.influx_database, settings.influx_online_token)
    return _online_client


def get_offline_client() -> InfluxDBClient3:
    global _offline_client
    if _offline_client is None:
        _offline_client = _make_client(settings.influx_offline_database, settings.influx_offline_token)
    return _offline_client


def _run_query(client: InfluxDBClient3, sql: str) -> pd.DataFrame:
    return client.query(query=sql, mode="pandas")


async def query_online(sql: str) -> pd.DataFrame:
    """Non-blocking query against the online (bf2_evonith_raw) database."""
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(_executor, _run_query, get_online_client(), sql)


async def query_offline(sql: str) -> pd.DataFrame:
    """Non-blocking query against the offline (bf2_evonith_offline_utc) database."""
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(_executor, _run_query, get_offline_client(), sql)
