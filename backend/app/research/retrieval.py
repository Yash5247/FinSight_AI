"""Dense Pinecone retrieval fused with BM25 over the caller's own chunks."""

import asyncio
from typing import Optional, Protocol

from app.persistence.repository import ResearchRepository
from app.research.lexical import bm25_rank, reciprocal_rank_fusion
from app.research.models import Evidence


class DenseSearch(Protocol):
    async def search(
        self,
        query: str,
        owner_id: str,
        document_ids: Optional[list[str]],
        top_k: int,
    ) -> list[Evidence]:
        """Owner-scoped dense search."""


class HybridRetriever:
    def __init__(self, repository: ResearchRepository, dense: Optional[DenseSearch] = None, top_k: int = 5) -> None:
        self._repository = repository
        self._dense = dense
        self._top_k = top_k

    async def retrieve(
        self,
        queries: list[str],
        owner_id: str,
        document_ids: Optional[list[str]],
    ) -> list[Evidence]:
        lexical_rows = self._repository.list_chunks(owner_id, document_ids)
        ranked = bm25_rank(queries, lexical_rows, k=self._top_k)
        by_id: dict[str, Evidence] = {}
        lexical_ids: list[str] = []
        for row, score in ranked:
            item = _from_row(row, score)
            by_id[item.evidence_id] = item
            lexical_ids.append(item.evidence_id)

        dense_ids: list[str] = []
        if self._dense is not None:
            for query in queries[:4]:
                found = await self._dense.search(query, owner_id, document_ids, self._top_k)
                for item in found:
                    by_id.setdefault(item.evidence_id, item)
                    dense_ids.append(item.evidence_id)

        fused = reciprocal_rank_fusion([lexical_ids, dense_ids] if dense_ids else [lexical_ids])
        ordered = sorted(by_id.values(), key=lambda item: fused.get(item.evidence_id, 0), reverse=True)
        deduped: list[Evidence] = []
        seen: set[str] = set()
        for item in ordered:
            if item.evidence_id in seen:
                continue
            seen.add(item.evidence_id)
            deduped.append(item)
        return deduped[: self._top_k]


def _from_row(row: dict, score: float) -> Evidence:
    return Evidence(
        evidence_id=row["evidence_id"],
        document_id=row["document_id"],
        source=row.get("source") or row["document_id"],
        page=row.get("page"),
        chunk_index=int(row.get("chunk_index") or 0),
        text=row["text"],
        score=score,
        company_name=row.get("company_name"),
    )


class PineconeDenseSearch:
    """Runs the synchronous Pinecone client off the event loop."""

    def __init__(self, service: object, top_k: int) -> None:
        self._service = service
        self._top_k = top_k

    async def search(self, query: str, owner_id: str, document_ids: Optional[list[str]], top_k: int) -> list[Evidence]:
        documents = await asyncio.to_thread(
            self._service.similarity_search,  # type: ignore[attr-defined]
            query,
            None if document_ids and len(document_ids) != 1 else (document_ids[0] if document_ids else None),
            top_k or self._top_k,
            owner_id,
            document_ids,
        )
        evidence: list[Evidence] = []
        for doc in documents:
            metadata = doc.metadata
            document_id = str(metadata.get("document_id"))
            chunk_index = int(metadata.get("chunk_index") or 0)
            evidence.append(
                Evidence(
                    evidence_id=f"{document_id}:{chunk_index}",
                    document_id=document_id,
                    source=str(metadata.get("source") or "document"),
                    page=int(metadata["page"]) if metadata.get("page") is not None else None,
                    chunk_index=chunk_index,
                    text=doc.page_content,
                    score=metadata.get("score"),
                    company_name=metadata.get("company_name"),
                )
            )
        return evidence
