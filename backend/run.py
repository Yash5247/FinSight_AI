"""Run the FinSight AI backend server."""

import os

import uvicorn

from app.config import get_settings


def _reload_enabled(settings) -> bool:
    """Reload only for a local dev process. Render sets RENDER and must stay single-process."""
    if os.environ.get("RENDER") or os.environ.get("RENDER_SERVICE_ID"):
        return False
    return settings.environment == "development"


def main() -> None:
    settings = get_settings()
    # Render and other PaaS providers inject PORT at runtime
    port = int(os.environ.get("PORT", settings.port))
    uvicorn.run(
        "app.main:app",
        host=settings.host or "0.0.0.0",
        port=port,
        reload=_reload_enabled(settings),
        log_level=settings.log_level.lower(),
    )


if __name__ == "__main__":
    main()
