"""Configuration validation step run during CI."""
import json
from pathlib import Path
import sys


class ConfigError(RuntimeError):
    """Raised when settings.json is missing required configuration keys."""


REQUIRED_KEYS = ("app_name", "environment", "database.url")


def _lookup(data: dict, dotted_key: str):
    cur = data
    for part in dotted_key.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def validate_config(path: Path) -> dict:
    """Load and validate JSON settings file."""
    if not path.exists():
        raise ConfigError(f"config file not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    for key in REQUIRED_KEYS:
        value = _lookup(data, key)
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ConfigError(f"missing required config key '{key}'")
    return data


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else Path("config/settings.json")
    try:
        data = validate_config(target)
    except (ConfigError, json.JSONDecodeError) as exc:
        print(f"ConfigError: {exc}", file=sys.stderr)
        return 1
    print(f"Config OK ({data['app_name']} / {data['environment']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
