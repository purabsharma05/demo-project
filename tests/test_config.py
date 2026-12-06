import json
import pytest

from app.config_check import ConfigError, validate_config


def test_valid_settings_passes(tmp_path):
    cfg = tmp_path / "settings.json"
    cfg.write_text(json.dumps({"app_name": "demo", "environment": "test", "database": {"url": "sqlite:///x.db"}}))
    assert validate_config(cfg)["app_name"] == "demo"


def test_missing_database_url_fails(tmp_path):
    cfg = tmp_path / "settings.json"
    cfg.write_text(json.dumps({"app_name": "demo", "environment": "test"}))
    with pytest.raises(ConfigError, match="database.url"):
        validate_config(cfg)
