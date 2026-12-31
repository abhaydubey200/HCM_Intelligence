"""FastAPI application entry point."""

from fastapi import FastAPI

from hcm import __version__
from hcm.api.health import router as health_router


def create_app() -> FastAPI:
    app = FastAPI(title="HCM Intelligence API", version=__version__)
    app.include_router(health_router)
    return app


app = create_app()
