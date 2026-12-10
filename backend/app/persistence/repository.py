"""SQLite persistence for documents, chunks, runs, feedback, and rule proposals."""

import json
import logging
import os
import sqlite3
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

from app.config import Settings


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def resolve_db_path(settings: Settings) -> Path:
    path = Path(settings.sqlite_path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parents[2] / path
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        return path
    except OSError:
        if not (os.environ.get("RENDER") or os.environ.get("RENDER_SERVICE_ID")):
            raise
        fallback = Path(tempfile.gettempdir()) / "finsight.db"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        logging.getLogger(__name__).warning(
            "SQLite path %s is not writable. Using %s. Render disk is ephemeral, so this history disappears on restart.",
            path,
            fallback,
        )
        return fallback


class ResearchRepository:
    """Repository boundary. Routes and agents do not write SQL themselves."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._init()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS documents (
                    document_id TEXT PRIMARY KEY,
                    owner_id TEXT NOT NULL,
                    filename TEXT NOT NULL,
                    company_name TEXT,
                    page_count INTEGER,
                    chunk_count INTEGER,
                    created_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_documents_owner ON documents(owner_id);

                CREATE TABLE IF NOT EXISTS chunks (
                    evidence_id TEXT PRIMARY KEY,
                    document_id TEXT NOT NULL,
                    owner_id TEXT NOT NULL,
                    chunk_index INTEGER NOT NULL,
                    page INTEGER,
                    company_name TEXT,
                    text TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_chunks_scope ON chunks(owner_id, document_id);

                CREATE TABLE IF NOT EXISTS runs (
                    run_id TEXT PRIMARY KEY,
                    owner_id TEXT NOT NULL,
                    payload TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_runs_owner ON runs(owner_id, created_at);

                CREATE TABLE IF NOT EXISTS feedback (
                    feedback_id TEXT PRIMARY KEY,
                    run_id TEXT NOT NULL,
                    owner_id TEXT NOT NULL,
                    comment TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS rule_proposals (
                    proposal_id TEXT PRIMARY KEY,
                    owner_id TEXT NOT NULL,
                    run_id TEXT,
                    rule_file TEXT NOT NULL,
                    changes_json TEXT NOT NULL,
                    rationale TEXT NOT NULL,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    decided_at TEXT
                );

                CREATE TABLE IF NOT EXISTS rule_overrides (
                    rule_file TEXT NOT NULL,
                    field TEXT NOT NULL,
                    value TEXT NOT NULL,
                    proposal_id TEXT NOT NULL,
                    PRIMARY KEY (rule_file, field)
                );
                """
            )

    def save_document(
        self,
        *,
        document_id: str,
        owner_id: str,
        filename: str,
        company_name: Optional[str],
        page_count: int,
        chunk_count: int,
        chunks: list[dict[str, Any]],
    ) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO documents
                (document_id, owner_id, filename, company_name, page_count, chunk_count, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (document_id, owner_id, filename, company_name, page_count, chunk_count, utc_now()),
            )
            conn.executemany(
                """
                INSERT INTO chunks
                (evidence_id, document_id, owner_id, chunk_index, page, company_name, text)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        chunk["evidence_id"],
                        document_id,
                        owner_id,
                        chunk["chunk_index"],
                        chunk.get("page"),
                        chunk.get("company_name"),
                        chunk["text"],
                    )
                    for chunk in chunks
                ],
            )

    def get_document(self, document_id: str, owner_id: str) -> Optional[dict[str, Any]]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM documents WHERE document_id = ? AND owner_id = ?",
                (document_id, owner_id),
            ).fetchone()
        return dict(row) if row else None

    def list_documents(self, owner_id: str) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM documents WHERE owner_id = ? ORDER BY created_at DESC",
                (owner_id,),
            ).fetchall()
        return [dict(row) for row in rows]

    def list_chunks(
        self,
        owner_id: str,
        document_ids: Optional[list[str]] = None,
    ) -> list[dict[str, Any]]:
        query = "SELECT * FROM chunks WHERE owner_id = ?"
        params: list[Any] = [owner_id]
        if document_ids:
            marks = ",".join("?" for _ in document_ids)
            query += f" AND document_id IN ({marks})"
            params.extend(document_ids)
        with self._connect() as conn:
            rows = conn.execute(query, params).fetchall()
        return [dict(row) for row in rows]

    def save_run(self, owner_id: str, run_id: str, payload: dict[str, Any]) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO runs (run_id, owner_id, payload, created_at) VALUES (?, ?, ?, ?)",
                (run_id, owner_id, json.dumps(payload), utc_now()),
            )

    def get_run(self, run_id: str, owner_id: str) -> Optional[dict[str, Any]]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT payload FROM runs WHERE run_id = ? AND owner_id = ?",
                (run_id, owner_id),
            ).fetchone()
        if not row:
            return None
        return json.loads(row["payload"])

    def list_runs(self, owner_id: str, limit: int = 20) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT payload FROM runs WHERE owner_id = ? ORDER BY created_at DESC LIMIT ?",
                (owner_id, limit),
            ).fetchall()
        summaries = []
        for row in rows:
            payload = json.loads(row["payload"])
            summaries.append(
                {
                    "run_id": payload["run_id"],
                    "question": payload["question"],
                    "status": payload["status"],
                    "overall_score": payload["evaluation"]["overall_score"],
                    "passed": payload["evaluation"]["passed"],
                    "duration_ms": payload["duration_ms"],
                    "started_at": payload["started_at"],
                }
            )
        return summaries

    def add_feedback(self, feedback_id: str, run_id: str, owner_id: str, comment: str) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO feedback (feedback_id, run_id, owner_id, comment, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (feedback_id, run_id, owner_id, comment[:4000], utc_now()),
            )

    def add_proposal(
        self,
        *,
        proposal_id: str,
        owner_id: str,
        run_id: Optional[str],
        rule_file: str,
        changes: dict[str, Any],
        rationale: str,
    ) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO rule_proposals
                (proposal_id, owner_id, run_id, rule_file, changes_json, rationale, status, created_at)
                VALUES (?, ?, ?, ?, ?, ?, 'pending', ?)
                """,
                (proposal_id, owner_id, run_id, rule_file, json.dumps(changes), rationale[:2000], utc_now()),
            )

    def list_proposals(self, owner_id: str) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM rule_proposals WHERE owner_id = ? ORDER BY created_at DESC",
                (owner_id,),
            ).fetchall()
        result = []
        for row in rows:
            item = dict(row)
            item["changes"] = json.loads(item.pop("changes_json"))
            result.append(item)
        return result

    def get_proposal(self, proposal_id: str, owner_id: str) -> Optional[dict[str, Any]]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM rule_proposals WHERE proposal_id = ? AND owner_id = ?",
                (proposal_id, owner_id),
            ).fetchone()
        if not row:
            return None
        item = dict(row)
        item["changes"] = json.loads(item.pop("changes_json"))
        return item

    def approve_proposal(self, proposal_id: str, owner_id: str) -> Optional[dict[str, Any]]:
        proposal = self.get_proposal(proposal_id, owner_id)
        if not proposal or proposal["status"] != "pending":
            return None
        with self._connect() as conn:
            conn.execute(
                "UPDATE rule_proposals SET status = 'approved', decided_at = ? WHERE proposal_id = ?",
                (utc_now(), proposal_id),
            )
            for field, value in proposal["changes"].items():
                conn.execute(
                    """
                    INSERT INTO rule_overrides (rule_file, field, value, proposal_id)
                    VALUES (?, ?, ?, ?)
                    ON CONFLICT(rule_file, field) DO UPDATE SET
                        value = excluded.value,
                        proposal_id = excluded.proposal_id
                    """,
                    (proposal["rule_file"], field, json.dumps(value), proposal_id),
                )
        return self.get_proposal(proposal_id, owner_id)

    def overrides(self) -> dict[str, dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute("SELECT rule_file, field, value FROM rule_overrides").fetchall()
        grouped: dict[str, dict[str, Any]] = {}
        for row in rows:
            grouped.setdefault(row["rule_file"], {})[row["field"]] = json.loads(row["value"])
        return grouped
