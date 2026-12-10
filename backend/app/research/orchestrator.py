"""Stateful research orchestration with bounded parallel work and retries."""

import asyncio
import time
import uuid
from datetime import datetime, timezone
from decimal import Decimal
from typing import Optional

from app.config import Settings
from app.persistence.repository import ResearchRepository
from app.research.evaluation import evaluate_answer
from app.research.financial_agent import calculate, extract_figures
from app.research.judge import DisabledJudge, Judge
from app.research.models import AgentEvent, AttemptRecord, ResearchAnswer, RunRecord
from app.research.planner import plan_query
from app.research.retrieval import HybridRetriever
from app.research.risk_agent import analyze_risks
from app.research.rules_loader import RuleBundle
from app.research.synthesis import DeterministicSynthesizer
from app.research.verification import verify


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def estimate_cost(rules: RuleBundle, model: str, prompt_tokens: int, completion_tokens: int) -> Optional[str]:
    prices = rules.prices.get("prices_per_million_tokens_usd", {}).get(model)
    if not prices:
        return None
    cost = (Decimal(prompt_tokens) * Decimal(str(prices["input"])) + Decimal(completion_tokens) * Decimal(str(prices["output"]))) / Decimal(1_000_000)
    return f"{cost:.8f}"


class ResearchOrchestrator:
    def __init__(
        self,
        *,
        retriever: HybridRetriever,
        repository: ResearchRepository,
        rules: RuleBundle,
        settings: Settings,
        synthesizer: Optional[object] = None,
        judge: Optional[Judge] = None,
    ) -> None:
        self._retriever = retriever
        self._repository = repository
        self._rules = rules
        self._settings = settings
        self._synthesizer = synthesizer or DeterministicSynthesizer()
        self._judge = judge or DisabledJudge()
        self._semaphore = asyncio.Semaphore(settings.research_max_concurrency)

    async def run(self, *, question: str, owner_id: str, document_ids: list[str]) -> RunRecord:
        started = time.perf_counter()
        started_at = _now()
        plan = plan_query(question)
        events: list[AgentEvent] = []
        evidence = []
        calculations = []
        risks = []
        figures = []
        attempts: list[AttemptRecord] = []
        answer = ResearchAnswer(status="incomplete", answer_text="", claims=[])
        evaluation = None
        feedback = ""
        llm_calls = 0

        for attempt in range(self._rules.retry.max_retries + 1):
            attempt_started = time.perf_counter()
            queries = list(plan.queries)
            if attempt and self._rules.retry.retrieve_again_on_retry:
                queries.append(feedback)

            evidence, retrieval_event = await self._timed("retrieval", self._retrieve(queries, owner_id, document_ids), attempt == 0)
            if attempt == 0:
                events.append(retrieval_event)

            if plan.needs_financial or plan.needs_risk:
                financial_task = self._guard("financial", self._financial(plan, evidence))
                risk_task = self._guard("risk", self._risk(plan, evidence))
                (calculations, figures, financial_event), (risks, risk_event) = await asyncio.gather(financial_task, risk_task)
                if attempt == 0:
                    events.extend([financial_event, risk_event])
            else:
                calculations, figures, risks = [], [], []
                if attempt == 0:
                    events.append(self._skip("financial"))
                    events.append(self._skip("risk"))

            answer = await self._synthesizer.synthesize(
                question=question,
                plan=plan,
                evidence=evidence,
                calculations=calculations,
                risks=risks,
                feedback=feedback,
            )
            checked = verify(answer, evidence, calculations)
            judge_payload = None
            judge_error = None
            if self._settings.use_llm_judge:
                llm_calls += 1
                try:
                    judge_payload = await asyncio.wait_for(
                        self._judge.score(question, answer),
                        timeout=self._settings.agent_timeout_seconds,
                    )
                except Exception as exc:
                    judge_error = exc.__class__.__name__
            evaluation = evaluate_answer(
                question=question,
                plan=plan,
                answer=answer,
                evidence=evidence,
                verification=checked,
                rules=self._rules,
                judge=judge_payload,
                judge_error=judge_error,
            )
            if retrieval_event.status == "timeout":
                evaluation.passed = False
                evaluation.hard_failures.append("retrieval_timeout")
                evaluation.feedback = "Retrieval timed out before evidence could be checked."
            attempts.append(
                AttemptRecord(
                    attempt=attempt + 1,
                    evaluation=evaluation,
                    duration_ms=int((time.perf_counter() - attempt_started) * 1000),
                    feedback_in=feedback,
                    answer_status=answer.status,
                )
            )
            if evaluation.passed:
                answer.status = "abstained" if not answer.claims else "verified"
                break
            feedback = evaluation.feedback
            if attempt == self._rules.retry.max_retries:
                answer.status = "abstained" if not evidence or not answer.claims else "unverified"
                break

        assert evaluation is not None
        finished_at = _now()
        record = RunRecord(
            run_id=str(uuid.uuid4()),
            owner_id=owner_id,
            question=question,
            document_ids=document_ids,
            status=answer.status,
            plan=plan,
            answer=answer,
            evaluation=evaluation,
            agents=events,
            attempts=attempts,
            evidence=evidence,
            calculations=calculations,
            risks=risks,
            figures=figures,
            rule_version=self._rules.version,
            started_at=started_at,
            finished_at=finished_at,
            duration_ms=int((time.perf_counter() - started) * 1000),
            retrieval_count=len(evidence),
            llm_calls=llm_calls,
            prompt_tokens=0,
            completion_tokens=0,
            estimated_cost_usd=estimate_cost(self._rules, self._settings.chat_model, 0, 0),
            failure_reasons=evaluation.hard_failures,
        )
        self._repository.save_run(owner_id, record.run_id, record.public_dict())
        return record

    async def _retrieve(self, queries: list[str], owner_id: str, document_ids: list[str]):
        async with self._semaphore:
            return await self._retriever.retrieve(queries, owner_id, document_ids or None)

    async def _financial(self, plan, evidence):
        if not plan.needs_financial:
            return [], []
        async with self._semaphore:
            figures = extract_figures(evidence)
            metrics = plan.metrics or []
            return calculate(metrics, figures), figures

    async def _risk(self, plan, evidence):
        if not plan.needs_risk:
            return []
        async with self._semaphore:
            await asyncio.sleep(0)
            return analyze_risks(evidence, self._rules.risk.get("keywords", {}))

    async def _guard(self, name: str, coro):
        started = time.perf_counter()
        started_at = _now()
        try:
            result = await asyncio.wait_for(coro, timeout=self._settings.agent_timeout_seconds)
            status = "ok"
            detail = ""
        except TimeoutError:
            result = ([], []) if name == "financial" else []
            status = "timeout"
            detail = "timed out"
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            result = ([], []) if name == "financial" else []
            status = "error"
            detail = exc.__class__.__name__
        event = AgentEvent(
            agent=name,
            status=status,  # type: ignore[arg-type]
            started_at=started_at,
            finished_at=_now(),
            duration_ms=int((time.perf_counter() - started) * 1000),
            detail=detail,
            parallel_group="analysis",
        )
        if name == "financial":
            calculations, figures = result if isinstance(result, tuple) else ([], [])
            return calculations, figures, event
        return result, event

    async def _timed(self, name: str, coro, record: bool):
        del record
        started = time.perf_counter()
        started_at = _now()
        try:
            result = await asyncio.wait_for(coro, timeout=self._settings.agent_timeout_seconds)
            status = "ok"
            detail = f"{len(result)} evidence"
        except TimeoutError:
            result = []
            status = "timeout"
            detail = "timed out"
        except Exception as exc:
            result = []
            status = "error"
            detail = exc.__class__.__name__
        event = AgentEvent(
            agent=name,
            status=status,  # type: ignore[arg-type]
            started_at=started_at,
            finished_at=_now(),
            duration_ms=int((time.perf_counter() - started) * 1000),
            detail=detail,
        )
        return result, event

    def _skip(self, name: str) -> AgentEvent:
        stamp = _now()
        return AgentEvent(agent=name, status="skipped", started_at=stamp, finished_at=stamp, duration_ms=0, detail="not required")
