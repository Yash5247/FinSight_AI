"""Shared API fixtures."""

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("SQLITE_PATH", str(tmp_path / "api.db"))
    monkeypatch.setenv("OPENAI_API_KEY", "")
    monkeypatch.setenv("PINECONE_API_KEY", "")
    from app.config import get_settings

    get_settings.cache_clear()
    from app.services import container as container_module

    container_module.services = container_module.ServiceContainer()
    from app.main import create_app
    from app.security.rate_limit import reset_rate_limits

    reset_rate_limits()
    return TestClient(create_app())


@pytest.fixture
def owner() -> str:
    return "owner-token-1"
