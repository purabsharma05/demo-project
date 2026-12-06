"""Inject a deterministic CI failure on the runner checkout without committing broken code."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def failed_test() -> None:
    target = ROOT / "app/billing.py"
    text = target.read_text(encoding="utf-8")
    assert "return total / parts" in text
    target.write_text(text.replace("return total / parts", "return total // parts"), encoding="utf-8")


def missing_dependency() -> None:
    (ROOT / "tests/test_external_client.py").write_text(
        "import httpx\n\n\ndef test_http_client_available():\n    assert httpx.__version__\n",
        encoding="utf-8",
    )


def syntax_error() -> None:
    target = ROOT / "app/billing.py"
    text = target.read_text(encoding="utf-8")
    assert "def calculate_subtotal(items: list[LineItem]) -> float:" in text
    target.write_text(
        text.replace(
            "def calculate_subtotal(items: list[LineItem]) -> float:",
            "def calculate_subtotal(items: list[LineItem]) -> float",
        ),
        encoding="utf-8",
    )


def invalid_config() -> None:
    target = ROOT / "config/settings.json"
    target.write_text(json.dumps({"app_name": "demo-project", "environment": "production"}, indent=2), encoding="utf-8")


def build_failure() -> None:
    target = ROOT / "pyproject.toml"
    text = target.read_text(encoding="utf-8")
    assert 'requires = ["setuptools>=68"]' in text
    target.write_text(text.replace('"setuptools>=68"', '"setuptools>=999"'), encoding="utf-8")


SCENARIOS = {
    "failed_test": ("test", failed_test),
    "missing_dependency": ("test", missing_dependency),
    "syntax_error": ("test", syntax_error),
    "invalid_config": ("test", invalid_config),
    "build_failure": ("build", build_failure),
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Inject a reproducible CI failure scenario.")
    parser.add_argument("scenario", choices=["none", *SCENARIOS])
    parser.add_argument("--stage", choices=["test", "build"], required=True)
    args = parser.parse_args()
    if args.scenario == "none":
        return 0
    stage, fn = SCENARIOS[args.scenario]
    if stage != args.stage:
        print(f"Scenario '{args.scenario}' applies to '{stage}'; skipping in '{args.stage}'.")
        return 0
    fn()
    print(f"Injected failure scenario: {args.scenario}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
