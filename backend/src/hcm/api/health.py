"""Liveness and readiness probes used by the container platform and deploy smoke tests."""

from fastapi import APIRouter, Response, status

from hcm.core.config import get_settings
from hcm.core.db import check_database, make_engine

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live")
def live() -> dict[str, str]:
    s = get_settings()
    return {"status": "ok", "version": s.version, "git_sha": s.git_sha}


@router.get("/ready")
def ready(response: Response) -> dict[str, str]:
    s = get_settings()
    url = s.effective_database_url
    if url is None:
        return {"status": "ok", "database": "not configured"}
    try:
        check_database(make_engine(url))
    except Exception:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {"status": "unavailable", "database": "error"}
    return {"status": "ok", "database": "ok"}
