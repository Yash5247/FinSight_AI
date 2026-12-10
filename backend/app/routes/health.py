"""Liveness, readiness, and dependency status. Liveness does not open AI clients."""

from typing import List

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from app import __version__
from app.config import Settings, get_settings
from app.models.schemas import HealthResponse
from app.persistence.repository import resolve_db_path

router = APIRouter(tags=["Health"])


def _sqlite_status(settings: Settings) -> dict:
    try:
        path = resolve_db_path(settings)
    except OSError as exc:
        return {"writable": False, "path": settings.sqlite_path, "detail": exc.__class__.__name__}
    return {
        "writable": True,
        "path": str(path),
        "durable": False,
        "detail": "SQLite on Render's filesystem is ephemeral unless a persistent disk is mounted at this path.",
    }


@router.get("/health", response_model=HealthResponse)
async def health_check(settings: Settings = Depends(get_settings)) -> HealthResponse:
    """Process liveness. Always HTTP 200 when the server can respond. Does not call OpenAI or Pinecone."""
    missing: List[str] = settings.missing_secrets()
    return HealthResponse(
        status="ok" if settings.is_fully_configured else "degraded",
        live=True,
        version=__version__,
        environment=settings.environment,
        pinecone_index=settings.pinecone_index_name,
        configured=settings.is_fully_configured,
        missing_env=missing,
    )


@router.get("/ready")
async def readiness(request: Request, settings: Settings = Depends(get_settings)) -> JSONResponse:
    """Configuration readiness. Does not call external AI services."""
    missing = settings.missing_secrets()
    rules_version = getattr(request.app.state, "rules_version", None)
    sqlite = _sqlite_status(settings)
    ready = settings.is_fully_configured and bool(rules_version) and sqlite["writable"]
    body = {
        "ready": ready,
        "configured": settings.is_fully_configured,
        "missing_env": missing,
        "rules_version": rules_version,
        "sqlite": sqlite,
    }
    return JSONResponse(status_code=200 if ready else 503, content=body)


@router.get("/health/dependencies")
async def dependencies(settings: Settings = Depends(get_settings)) -> dict:
    """Reports whether external credentials exist. It does not connect to OpenAI or Pinecone."""
    missing = set(settings.missing_secrets())
    return {
        "probed": False,
        "openai": "missing" if "OPENAI_API_KEY" in missing else "configured",
        "pinecone": "missing" if "PINECONE_API_KEY" in missing else "configured",
        "detail": "This endpoint does not make a network call. A missing key is a configuration gap, not a liveness failure.",
    }
