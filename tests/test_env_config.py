from app.env_config import load_config


def test_load_config_reads_dotenv_file(tmp_path, monkeypatch):
    for key in ("APP_NAME", "INTELLIOPS_API_URL", "INTELLIOPS_API_KEY"):
        monkeypatch.delenv(key, raising=False)
    env_file = tmp_path / ".env"
    env_file.write_text(
        "APP_NAME=custom-demo\n"
        "INTELLIOPS_API_URL=https://intelliops.example.com\n"
        "INTELLIOPS_API_KEY=test-key-123\n"
    )
    cfg = load_config(env_file)
    assert cfg.app_name == "custom-demo"
    assert cfg.intelliops_api_url == "https://intelliops.example.com"
    assert cfg.intelliops_api_key == "test-key-123"


def test_process_env_overrides_dotenv(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"
    env_file.write_text("INTELLIOPS_API_URL=http://localhost:8000\n")
    monkeypatch.setenv("INTELLIOPS_API_URL", "https://override.example.com")
    cfg = load_config(env_file)
    assert cfg.intelliops_api_url == "https://override.example.com"
