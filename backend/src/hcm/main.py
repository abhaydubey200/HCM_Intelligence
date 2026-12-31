"""FastAPI application entry point."""

from fastapi import FastAPI

from hcm import __version__
from hcm.api.health import router as health_router
from hcm.core.config import get_settings
from hcm.core.observability import RequestContextMiddleware, configure_logging


def create_app() -> FastAPI:
    settings = get_settings()
    configure_logging(settings.log_level)
    docs = settings.environment != "production"
    app = FastAPI(
        title="HCM Intelligence API",
        version=__version__,
        docs_url="/docs" if docs else None,
        redoc_url=None,
        openapi_url="/openapi.json" if docs else None,
    )
    app.add_middleware(RequestContextMiddleware)
    app.include_router(health_router)
    return app


app = create_app()
