from fastapi.testclient import TestClient

from hcm.core.config import get_settings
from hcm.main import app


def test_live() -> None:
    r = TestClient(app).get("/health/live")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_ready_without_database(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    monkeypatch.delenv("HCM_DATABASE_URL", raising=False)
    get_settings.cache_clear()
    r = TestClient(app).get("/health/ready")
    assert r.status_code == 200
    assert r.json()["database"] == "not configured"


def test_ready_database_unreachable(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    monkeypatch.setenv("HCM_DATABASE_URL", "postgresql+psycopg://x:y@127.0.0.1:1/none?connect_timeout=1")
    get_settings.cache_clear()
    r = TestClient(app).get("/health/ready")
    assert r.status_code == 503
    get_settings.cache_clear()
