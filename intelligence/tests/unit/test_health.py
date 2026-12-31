from fastapi.testclient import TestClient

from hcm_intelligence.main import app


def test_live() -> None:
    r = TestClient(app).get("/health/live")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_ready() -> None:
    r = TestClient(app).get("/health/ready")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
