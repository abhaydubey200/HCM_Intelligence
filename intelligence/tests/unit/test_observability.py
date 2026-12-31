import json
import logging

from fastapi.testclient import TestClient

from hcm_intelligence.core.observability import JsonFormatter, request_id_var
from hcm_intelligence.main import app


def test_security_headers_and_request_id() -> None:
    r = TestClient(app).get("/health/live")
    assert r.headers["X-Content-Type-Options"] == "nosniff"
    assert r.headers["X-Frame-Options"] == "DENY"
    assert "max-age" in r.headers["Strict-Transport-Security"]
    assert len(r.headers["X-Request-ID"]) == 32


def test_incoming_request_id_is_kept() -> None:
    r = TestClient(app).get("/health/live", headers={"X-Request-ID": "abc-123"})
    assert r.headers["X-Request-ID"] == "abc-123"


def test_oversized_request_id_is_replaced() -> None:
    r = TestClient(app).get("/health/live", headers={"X-Request-ID": "x" * 500})
    assert r.headers["X-Request-ID"] != "x" * 500


def test_json_log_line() -> None:
    token = request_id_var.set("rid-1")
    try:
        rec = logging.LogRecord("t", logging.INFO, __file__, 1, "hello", None, None)
        rec.status = 200
        line = json.loads(JsonFormatter().format(rec))
    finally:
        request_id_var.reset(token)
    assert line["msg"] == "hello" and line["request_id"] == "rid-1" and line["status"] == 200
