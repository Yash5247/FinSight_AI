"""PDF upload endpoint."""

import asyncio
from typing import Optional

from fastapi import APIRouter, Depends, File, Form, UploadFile

from app.config import get_settings
from app.core.exceptions import FinSightError, PDFProcessingError, VectorStoreError
from app.logging_config import get_logger
from app.models.schemas import UploadResponse
from app.security.owner import require_owner
from app.security.rate_limit import enforce_rate_limit
from app.services.pdf_service import PDFService
from app.services.pinecone_service import PineconeService

logger = get_logger(__name__)
router = APIRouter(tags=["Upload"])


def get_pdf_service() -> PDFService:
    return PDFService()


def get_pinecone_service() -> PineconeService:
    from app.services.container import services

    return services.get_pinecone_service()


def get_repository():
    from app.services.container import services

    return services.get_repository()


@router.post("/upload", response_model=UploadResponse)
async def upload_pdf(
    file: UploadFile = File(..., description="Annual report PDF file"),
    company_name: Optional[str] = Form(default=None, description="Optional company name override"),
    owner_id: str = Depends(require_owner),
    pdf_service: PDFService = Depends(get_pdf_service),
    vector_service: PineconeService = Depends(get_pinecone_service),
    repository=Depends(get_repository),
) -> UploadResponse:
    """
    Upload a PDF annual report, extract text, chunk, embed, and store in Pinecone.
    The document is bound to the caller and is not searchable by other owners.
    """
    enforce_rate_limit(owner_id, get_settings().rate_limit_per_minute)
    filename = file.filename or "document.pdf"
    logger.info("Upload request received: %s", filename)

    try:
        content = await file.read()
        await asyncio.to_thread(pdf_service.validate_pdf, content, filename)
        page_texts, page_count = await asyncio.to_thread(pdf_service.extract_text, content)
        detected_company = company_name or pdf_service.detect_company_name(filename, page_texts)
        document_id, chunk_count, chunks = await asyncio.to_thread(
            vector_service.index_document,
            page_texts,
            filename,
            detected_company,
            owner_id,
        )
        repository.save_document(
            document_id=document_id,
            owner_id=owner_id,
            filename=filename,
            company_name=detected_company,
            page_count=page_count,
            chunk_count=chunk_count,
            chunks=chunks,
        )
        return UploadResponse(
            document_id=document_id,
            filename=filename,
            company_name=detected_company,
            page_count=page_count,
            chunk_count=chunk_count,
            message=f"Successfully indexed {chunk_count} chunks from {page_count} pages.",
        )
    except PDFProcessingError as exc:
        logger.warning("PDF processing error: %s", exc.message)
        raise
    except VectorStoreError as exc:
        logger.error("Vector store error: %s", exc.message)
        raise
    except Exception as exc:
        logger.exception("Unexpected upload error")
        raise FinSightError("Upload failed.") from exc
