"""Liveness stays fast and does not construct AI clients."""

def test_health_is_live_without_pinecone(client, monkeypatch):
    def boom(self, *args, **kwargs):
        raise AssertionError("Pinecone was constructed during health")

    monkeypatch.setattr("app.services.pinecone_service.PineconeService.__init__", boom)
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["live"] is True
    assert body["configured"] is False
    assert "OPENAI_API_KEY" in body["missing_env"]
    assert "PINECONE_API_KEY" in body["missing_env"]
    assert body["status"] == "degraded"


def test_ready_and_dependencies_do_not_call_providers(client, monkeypatch):
    def boom(self, *args, **kwargs):
        raise AssertionError("Pinecone was constructed during readiness")

    monkeypatch.setattr("app.services.pinecone_service.PineconeService.__init__", boom)
    ready = client.get("/ready")
    assert ready.status_code == 503
    payload = ready.json()
    assert payload["ready"] is False
    assert payload["sqlite"]["writable"] is True

    deps = client.get("/health/dependencies")
    assert deps.status_code == 200
    assert deps.json()["probed"] is False
    assert deps.json()["openai"] == "missing"
    assert deps.json()["pinecone"] == "missing"


def test_server_settings_bind_defaults():
    from app.config import Settings

    settings = Settings(openai_api_key="", pinecone_api_key="", host="0.0.0.0", port=8000)
    assert settings.host == "0.0.0.0"
    assert settings.port == 8000
