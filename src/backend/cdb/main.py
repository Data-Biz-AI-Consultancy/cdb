from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from cdb.api.v1.health import router as root_health_router
from cdb.api.v1.router import api_v1_router
from cdb.core.config import settings
from cdb.core.errors import register_error_handlers
from cdb.core.init_db import (
    ensure_database_exists,
    ensure_initial_admin,
    run_migrations,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic: ensure PostgreSQL target database exists
    ensure_database_exists(settings.SYNC_DATABASE_URL)
    # Run Alembic migrations automatically on startup
    run_migrations()
    # Seed initial admin user if configured and missing
    await ensure_initial_admin()
    # Optional background check to backfill unlinked intake records if enabled
    if settings.AUTO_BACKFILL_ON_STARTUP:
        import asyncio

        from cdb.services.ingestion.backfill import run_background_backfill_if_needed

        asyncio.create_task(run_background_backfill_if_needed())
    yield
    # Shutdown logic


def create_application() -> FastAPI:
    application = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        description="CDB (Client DataBase) - Open-source business relationship OS and Customer Data Platform",
        lifespan=lifespan,
    )

    # CORS
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Error handling envelope registration
    register_error_handlers(application)

    # Root health endpoint
    application.include_router(root_health_router)

    # API v1 Router
    application.include_router(api_v1_router)

    return application


app = create_application()
