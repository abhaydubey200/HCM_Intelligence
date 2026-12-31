"""Liveness and readiness probes for the AI service."""

from fastapi import APIRouter

from hcm_intelligence.core.config import get_settings

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live")
def live() -> dict[str, str]:
    s = get_settings()
    return {"status": "ok", "version": s.version, "git_sha": s.git_sha}


@router.get("/ready")
def ready() -> dict[str, str]:
    # The AI service holds no transactional data. Dependencies (model provider, vector store)
    # are added to readiness when they are introduced.
    return {"status": "ok"}
