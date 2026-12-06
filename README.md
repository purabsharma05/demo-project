# demo-project

Sample Python billing & configuration validation project wired to **IntelliOps** (`major-project`) for AI-powered CI/CD failure analysis.

## Setup

```bash
cp .env.example .env
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m app.config_check config/settings.json
python -m pytest -v
```

## Environment variables (`.env`)

- `INTELLIOPS_API_URL`: Base URL of your IntelliOps backend (public tunnel URL for GitHub Actions, or `http://localhost:8000` locally).
- `INTELLIOPS_API_KEY`: API key matching `INGEST_API_KEY` in `major-project/.env`.

## GitHub Actions integration

1. Add two repository secrets in **Settings → Secrets and variables → Actions**:
   - `INTELLIOPS_API_URL`
   - `INTELLIOPS_API_KEY`
2. `.github/workflows/ci.yml` runs tests, config validation, and package build.
3. `.github/workflows/intelliops-report.yml` runs on `workflow_run` completion of `CI` and sends failed logs to `POST /api/analyze` (or successful status to `POST /api/runs`).

## Triggering test failure scenarios

In GitHub **Actions → CI → Run workflow**, choose a `scenario`:

- `none`: normal passing run
- `failed_test`: integer division bug in `app/billing.py`
- `missing_dependency`: imports uninstalled `httpx` in a test
- `syntax_error`: missing colon in `app/billing.py`
- `invalid_config`: removes `database.url` from `config/settings.json`
- `build_failure`: sets impossible `setuptools>=999` constraint in `pyproject.toml`
