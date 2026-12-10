"""Optional LLM judge. Scores are estimates and cannot override hard failures."""

import json
from typing import Any, Optional, Protocol

from app.research.models import ResearchAnswer


class Judge(Protocol):
    async def score(self, question: str, answer: ResearchAnswer) -> dict[str, Any]:
        """Return a dict with numeric metric estimates."""


class DisabledJudge:
    async def score(self, question: str, answer: ResearchAnswer) -> dict[str, Any]:
        del question, answer
        return {}


class JsonJudge:
    """Parses a structured judge payload. Invalid payloads raise ValueError."""

    def __init__(self, raw: str) -> None:
        self._raw = raw

    async def score(self, question: str, answer: ResearchAnswer) -> dict[str, Any]:
        del question, answer
        try:
            payload = json.loads(self._raw)
        except json.JSONDecodeError as exc:
            raise ValueError("Judge response was not valid JSON") from exc
        if not isinstance(payload, dict):
            raise ValueError("Judge response must be a JSON object")
        for key in ("groundedness", "answer_relevance", "completeness"):
            if key in payload and not isinstance(payload[key], (int, float)):
                raise ValueError(f"Judge field {key} is not numeric")
        payload["estimate"] = True
        return payload
