from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from geo_service.api.cities.router import router as cities_router
from geo_service.api.countries.router import router as countries_router
from geo_service.api.languages.router import router as languages_router
from geo_service.api.states.router import router as states_router
from geo_service.config import settings
from geo_service.core.logging import configure_logging
from geo_service.database import engine
from geo_service.exceptions import register_exception_handlers
from geo_service.middleware import RequestLogMiddleware


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    configure_logging(settings.log_level)
    yield
    engine.dispose()


def health() -> dict[str, str]:
    return {"status": "ok"}


def create_app() -> FastAPI:
    app = FastAPI(title="Geo Service", version="0.1.0", lifespan=lifespan)
    app.add_middleware(RequestLogMiddleware)
    register_exception_handlers(app)
    app.include_router(countries_router)
    app.include_router(states_router)
    app.include_router(cities_router)
    app.include_router(languages_router)
    app.add_api_route("/health", health, tags=["health"])
    return app


app = create_app()
