"""Verified research runs. Chat remains available for the original RAG path."""

import uuid
from typing import Any, Optional

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from app.config import get_settings
from app.core.exceptions import AccessDeniedError, FinSightError
from app.logging_config import get_logger
from app.security.owner import require_owner
from app.security.rate_limit import enforce_rate_limit
from app.research.rules_loader import validate_override

logger = get_logger(__name__)
router = APIRouter(prefix="/research", tags=["Research"])


class ResearchRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)
    document_ids: list[str] = Field(default_factory=list, max_length=8)


class FeedbackRequest(BaseModel):
    comment: str = Field(..., min_length=1, max_length=4000)
    rule_file: Optional[str] = None
    changes: Optional[dict[str, Any]] = None


def get_orchestrator():
    from app.services.container import services

    return services.get_orchestrator()


def get_repository():
    from app.services.container import services

    return services.get_repository()


def _owned_documents(repository, owner_id: str, document_ids: list[str]) -> list[str]:
    if document_ids:
        for document_id in document_ids:
            if not repository.get_document(document_id, owner_id):
                raise AccessDeniedError("You do not have access to one of the requested documents.")
        return document_ids
    return [row["document_id"] for row in repository.list_documents(owner_id)]


@router.post("")
async def start_research(
    body: ResearchRequest,
    owner_id: str = Depends(require_owner),
    orchestrator=Depends(get_orchestrator),
    repository=Depends(get_repository),
) -> dict[str, Any]:
    """Run the research workflow and return the stored result. JSON is the fallback if SSE is not used."""
    enforce_rate_limit(owner_id, get_settings().rate_limit_per_minute)
    document_ids = _owned_documents(repository, owner_id, body.document_ids)
    logger.info("Research request: question_len=%d documents=%d", len(body.question), len(document_ids))
    try:
        record = await orchestrator.run(question=body.question.strip(), owner_id=owner_id, document_ids=document_ids)
    except AccessDeniedError:
        raise
    except Exception as exc:
        logger.exception("Research failed")
        raise FinSightError("Research failed.") from exc
    return record.public_dict()


@router.get("/history")
async def history(owner_id: str = Depends(require_owner), repository=Depends(get_repository)) -> dict[str, Any]:
    return {"runs": repository.list_runs(owner_id)}


@router.get("/{run_id}")
async def get_run(run_id: str, owner_id: str = Depends(require_owner), repository=Depends(get_repository)) -> dict[str, Any]:
    payload = repository.get_run(run_id, owner_id)
    if not payload:
        raise AccessDeniedError("Run not found for this session.")
    return payload


@router.get("/{run_id}/status")
async def run_status(run_id: str, owner_id: str = Depends(require_owner), repository=Depends(get_repository)) -> dict[str, Any]:
    payload = repository.get_run(run_id, owner_id)
    if not payload:
        raise AccessDeniedError("Run not found for this session.")
    return {
        "run_id": payload["run_id"],
        "status": payload["status"],
        "passed": payload["evaluation"]["passed"],
        "overall_score": payload["evaluation"]["overall_score"],
        "agents": payload["agents"],
        "attempts": len(payload["attempts"]),
        "duration_ms": payload["duration_ms"],
    }


@router.get("/{run_id}/events")
async def run_events(run_id: str, owner_id: str = Depends(require_owner), repository=Depends(get_repository)) -> StreamingResponse:
    """Replay stored agent events. Live token streaming is not implied."""
    payload = repository.get_run(run_id, owner_id)
    if not payload:
        raise AccessDeniedError("Run not found for this session.")

    def stream():
        for event in payload["agents"]:
            yield f"data: {event}\n\n".replace("'", '"') if False else _sse(event)
        yield "data: {\"event\": \"complete\"}\n\n"

    return StreamingResponse(stream(), media_type="text/event-stream")


def _sse(event: dict) -> str:
    import json

    return f"data: {json.dumps(event)}\n\n"


@router.post("/{run_id}/feedback")
async def feedback(
    run_id: str,
    body: FeedbackRequest,
    owner_id: str = Depends(require_owner),
    repository=Depends(get_repository),
) -> dict[str, Any]:
    if not repository.get_run(run_id, owner_id):
        raise AccessDeniedError("Run not found for this session.")
    feedback_id = str(uuid.uuid4())
    repository.add_feedback(feedback_id, run_id, owner_id, body.comment)
    proposal_id = None
    if body.rule_file and body.changes is not None:
        try:
            changes = validate_override(body.rule_file, body.changes)
        except ValueError as exc:
            from fastapi import HTTPException

            raise HTTPException(status_code=400, detail=str(exc)) from exc
        proposal_id = str(uuid.uuid4())
        repository.add_proposal(
            proposal_id=proposal_id,
            owner_id=owner_id,
            run_id=run_id,
            rule_file=body.rule_file,
            changes=changes,
            rationale=body.comment,
        )
    return {"feedback_id": feedback_id, "proposal_id": proposal_id, "status": "pending" if proposal_id else "recorded"}
