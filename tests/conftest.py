"""
Shared pytest fixtures.

Integration tests (marked with @pytest.mark.integration) require a .env file
with valid InfluxDB credentials. They are skipped automatically when the
required environment variables are not set.
"""

import os

import pytest
from dotenv import load_dotenv

# Load .env so integration tests pick up credentials
load_dotenv()


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "integration: requires live InfluxDB connection",
    )


def pytest_collection_modifyitems(config, items):
    """Skip integration tests when InfluxDB credentials are not available."""
    missing = not (
        os.getenv("INFLUX_HOST")
        and os.getenv("INFLUX_ONLINE_TOKEN")
        and os.getenv("INFLUX_OFFLINE_TOKEN")
    )
    skip_integration = pytest.mark.skip(reason="InfluxDB credentials not set in .env")
    for item in items:
        if "integration" in item.keywords and missing:
            item.add_marker(skip_integration)
