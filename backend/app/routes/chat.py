"""Chat endpoint."""

from fastapi import APIRouter, Depends

from app.config import get_settings
from app.core.exceptions import AccessDeniedError, DocumentNotFoundError, FinSightError, RAGError, VectorStoreError
from app.logging_config import get_logger
from app.models.schemas import ChatRequest, ChatResponse
from app.security.owner import require_owner
from app.security.rate_limit import enforce_rate_limit
from app.services.rag_service import RAGService

logger = get_logger(__name__)
router = APIRouter(tags=["Chat"])


def get_rag_service() -> RAGService:
    from app.services.container import services

    return services.get_rag_service()


def get_repository():
    from app.services.container import services

    return services.get_repository()


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    owner_id: str = Depends(require_owner),
    rag: RAGService = Depends(get_rag_service),
    repository=Depends(get_repository),
) -> ChatResponse:
    """
    Ask a natural language question about uploaded annual reports.
    Results are limited to documents owned by the caller.
    """
    enforce_rate_limit(owner_id, get_settings().rate_limit_per_minute)
    logger.info("Chat request: question_len=%d, scoped=%s", len(request.question), bool(request.document_id))

    document_ids = None
    if request.document_id:
        if not repository.get_document(request.document_id, owner_id):
            raise AccessDeniedError("You do not have access to that document.")
    else:
        document_ids = [row["document_id"] for row in repository.list_documents(owner_id)]
        if not document_ids:
            return ChatResponse(
                answer="Upload a report before asking a question. I will only search documents owned by this session.",
                citations=[],
                document_id=None,
            )

    try:
        return await rag.answer_question(
            question=request.question.strip(),
            document_id=request.document_id,
            owner_id=owner_id,
            document_ids=document_ids,
        )
    except DocumentNotFoundError as exc:
        logger.warning("Document not found")
        raise
    except (RAGError, VectorStoreError) as exc:
        logger.error("Chat error: %s", exc.message)
        raise
    except Exception as exc:
        logger.exception("Unexpected chat error")
        raise FinSightError("Chat failed.") from exc
