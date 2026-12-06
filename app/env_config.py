"""Lightweight .env loader and runtime configuration for demo-project."""
from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    """Application and IntelliOps runtime configuration."""

    app_name: str
    app_env: str
    log_level: str
    database_url: str
    intelliops_api_url: str
    intelliops_api_key: str


def parse_dotenv(path: Path) -> dict[str, str]:
    """Parse key=value pairs from a .env file without modifying process env."""
    if not path.exists():
        return {}
    values: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, raw_val = line.split("=", 1)
        val = raw_val.split("#", 1)[0].strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
            val = val[1:-1]
        values[key.strip()] = val
    return values


def load_config(env_path: Path | None = None) -> AppConfig:
    """Load configuration from process environment with .env fallback."""
    file_vars = parse_dotenv(env_path or Path(".env"))

    def get(name: str, default: str = "") -> str:
        return os.environ.get(name) or file_vars.get(name, default)

    return AppConfig(
        app_name=get("APP_NAME", "demo-project"),
        app_env=get("APP_ENV", "development"),
        log_level=get("LOG_LEVEL", "INFO"),
        database_url=get("DATABASE_URL", "sqlite:///./demo.db"),
        intelliops_api_url=get("INTELLIOPS_API_URL", "http://localhost:8000"),
        intelliops_api_key=get("INTELLIOPS_API_KEY", ""),
    )
