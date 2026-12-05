
from pathlib import Path


def test_app_file_exists():
    assert Path("app.py").exists()


def test_app_contains_title():
    app_code = Path("app.py").read_text(encoding="utf-8")
    assert "ZettaCloud DevOps CI/CD Demo" in app_code


def test_app_contains_success_message():
    app_code = Path("app.py").read_text(encoding="utf-8")
    assert "Application is running successfully!" in app_code
