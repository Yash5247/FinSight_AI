from app.security.rate_limit import reset_rate_limits


def _seed(owner: str):
    from app.services.container import services

    services.get_repository().save_document(
        document_id="doc-a",
        owner_id=owner,
        filename="alpha.pdf",
        company_name="Alpha",
        page_count=1,
        chunk_count=2,
        chunks=[
            {"evidence_id": "doc-a:0", "chunk_index": 0, "page": 1, "company_name": "Alpha", "text": "Revenue | FY2023 | INR | 1000 | crore | consolidated"},
            {"evidence_id": "doc-a:1", "chunk_index": 1, "page": 2, "company_name": "Alpha", "text": "Revenue | FY2024 | INR | 1100 | crore | consolidated"},
        ],
    )


def test_chat_requires_owner(client):
    response = client.post("/chat", json={"question": "What was revenue?"})
    assert response.status_code == 401
    assert response.json()["detail"]


def test_research_denies_foreign_document(client, owner):
    _seed(owner)
    response = client.post(
        "/research",
        headers={"X-Owner-Token": owner},
        json={"question": "What was revenue growth?", "document_ids": ["someone-elses-doc"]},
    )
    assert response.status_code == 403


def test_research_endpoint_returns_score(client, owner):
    reset_rate_limits()
    _seed(owner)
    response = client.post(
        "/research",
        headers={"X-Owner-Token": owner},
        json={"question": "What was revenue growth?", "document_ids": ["doc-a"]},
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["status"] == "verified"
    assert body["evaluation"]["passed"] is True
    assert "run_id" in body
    history = client.get("/research/history", headers={"X-Owner-Token": owner})
    assert history.status_code == 200
    assert history.json()["runs"]
    other = client.get(f"/research/{body['run_id']}", headers={"X-Owner-Token": "other-owner-99"})
    assert other.status_code == 403


def test_rule_proposal_requires_approval_and_rejects_code(client, owner):
    reset_rate_limits()
    _seed(owner)
    created = client.post(
        "/research",
        headers={"X-Owner-Token": owner},
        json={"question": "What was revenue growth?", "document_ids": ["doc-a"]},
    ).json()
    bad = client.post(
        f"/research/{created['run_id']}/feedback",
        headers={"X-Owner-Token": owner},
        json={"comment": "print('owned')", "rule_file": "evaluation.json", "changes": {"__code__": "import os"}},
    )
    assert bad.status_code == 500 or bad.status_code == 422 or bad.status_code == 400
    good = client.post(
        f"/research/{created['run_id']}/feedback",
        headers={"X-Owner-Token": owner},
        json={"comment": "Lower the gate for a review.", "rule_file": "evaluation.json", "changes": {"threshold": 80}},
    )
    assert good.status_code == 200, good.text
    proposal_id = good.json()["proposal_id"]
    listed = client.get("/rules/proposals", headers={"X-Owner-Token": owner}).json()["proposals"]
    assert listed[0]["status"] == "pending"
    approved = client.post(f"/rules/proposals/{proposal_id}/approve", headers={"X-Owner-Token": owner})
    assert approved.status_code == 200
    exported = client.get(f"/rules/proposals/{proposal_id}/export", headers={"X-Owner-Token": owner})
    assert "threshold" in exported.text
    assert "does not rewrite Python" in exported.text


def test_benchmark_endpoint_reports_when_missing(client, tmp_path, monkeypatch):
    monkeypatch.setenv("BENCHMARK_RESULTS_PATH", str(tmp_path / "missing.json"))
    from app.config import get_settings

    get_settings.cache_clear()
    response = client.get("/benchmarks/latest")
    assert response.status_code == 200
    assert response.json()["live_api"] == "not_executed"
