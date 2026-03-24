from pathlib import Path

import yaml
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    influx_host: str
    influx_org: str

    # Separate read tokens per bucket
    influx_online_token: str
    influx_offline_token: str

    influx_database: str
    influx_offline_database: str

    influx_cert_path: str | None = None

    mcp_host: str = "0.0.0.0"
    mcp_port: int = 8765
    mcp_api_key: str

    measurements_config: str = "config/measurements.yaml"

    def load_measurements(self) -> dict:
        path = Path(self.measurements_config)
        with path.open() as f:
            return yaml.safe_load(f)

    def read_cert(self) -> bytes | None:
        if self.influx_cert_path:
            return Path(self.influx_cert_path).read_bytes()
        return None


settings = Settings()
