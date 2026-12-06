from pathlib import Path

APP_FILE = Path(__file__).parent / "app.py"


def test_app_file_exists():
    assert APP_FILE.exists()


def test_app_contains_zetta_cloud_branding():
    app_code = APP_FILE.read_text(encoding="utf-8")
    assert "ZettaCloud" in app_code
    assert "DevOps CI/CD Monitoring Dashboard" in app_code


def test_app_contains_dashboard_sections():
    app_code = APP_FILE.read_text(encoding="utf-8")
    assert "Application Overview" in app_code
    assert "CI/CD Pipeline Status" in app_code
    assert "Deployment Information" in app_code
