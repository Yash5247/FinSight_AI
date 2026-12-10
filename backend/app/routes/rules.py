"""Rule proposals stay inactive until the same owner explicitly approves them."""

from typing import Any

from fastapi import APIRouter, Depends
from fastapi.responses import PlainTextResponse

from app.core.exceptions import AccessDeniedError
from app.security.owner import require_owner

router = APIRouter(prefix="/rules", tags=["Rules"])


def get_repository():
    from app.services.container import services

    return services.get_repository()


@router.get("/proposals")
async def list_proposals(owner_id: str = Depends(require_owner), repository=Depends(get_repository)) -> dict[str, Any]:
    return {"proposals": repository.list_proposals(owner_id)}


@router.post("/proposals/{proposal_id}/approve")
async def approve(proposal_id: str, owner_id: str = Depends(require_owner), repository=Depends(get_repository)) -> dict[str, Any]:
    approved = repository.approve_proposal(proposal_id, owner_id)
    if not approved:
        raise AccessDeniedError("Proposal not found or already decided.")
    from app.services.container import services

    services._orchestrator = None
    services._rules = None
    return {"status": "approved", "proposal_id": proposal_id, "active": True}


@router.get("/proposals/{proposal_id}/export", response_class=PlainTextResponse)
async def export_proposal(proposal_id: str, owner_id: str = Depends(require_owner), repository=Depends(get_repository)) -> str:
    """Return a reviewable Markdown diff. It does not modify rule files."""
    proposal = repository.get_proposal(proposal_id, owner_id)
    if not proposal:
        raise AccessDeniedError("Proposal not found for this session.")
    lines = [
        f"# Proposed rule change {proposal['proposal_id']}",
        "",
        f"- Status: {proposal['status']}",
        f"- File: `{proposal['rule_file']}`",
        f"- Rationale: {proposal['rationale']}",
        "",
        "```json",
        str(proposal["changes"]).replace("'", '"'),
        "```",
        "",
        "This export is not applied until it is reviewed and the approval endpoint is called.",
        "Approving stores an allowlisted override. It does not rewrite Python code.",
    ]
    return "\n".join(lines)
