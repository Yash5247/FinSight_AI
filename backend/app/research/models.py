"""Typed research records shared by agents, evaluation, and the API."""

from decimal import Decimal
from typing import Any, Literal, Optional

from pydantic import BaseModel, Field


ClaimKind = Literal["verified_fact", "derived_calculation", "uncertain"]
AnswerStatus = Literal["verified", "unverified", "abstained", "incomplete"]
TaskType = Literal["factual", "financial_calculation", "comparison", "risk_analysis", "general"]
AgentStatus = Literal["skipped", "ok", "error", "timeout", "cancelled"]


class Evidence(BaseModel):
    evidence_id: str
    document_id: str
    source: str
    page: Optional[int] = None
    chunk_index: int = 0
    text: str
    score: Optional[float] = None
    company_name: Optional[str] = None


class Figure(BaseModel):
    name: str
    value: Optional[Decimal] = None
    currency: Optional[str] = None
    unit: Optional[str] = None
    period: Optional[str] = None
    statement: Literal["standalone", "consolidated", "unknown"] = "unknown"
    evidence_id: str
    company_name: Optional[str] = None


class Calculation(BaseModel):
    metric: str
    value: Optional[Decimal] = None
    missing: bool = False
    error: Optional[str] = None
    evidence_ids: list[str] = Field(default_factory=list)
    currency: Optional[str] = None
    unit: Optional[str] = None
    statement: Optional[str] = None
    period_from: Optional[str] = None
    period_to: Optional[str] = None
    company_name: Optional[str] = None


class RiskFinding(BaseModel):
    category: str
    text: str
    evidence_id: str
    company_name: Optional[str] = None


class Claim(BaseModel):
    claim_id: str
    text: str
    kind: ClaimKind
    evidence_ids: list[str] = Field(default_factory=list)
    metric: Optional[str] = None
    value: Optional[Decimal] = None
    currency: Optional[str] = None
    unit: Optional[str] = None
    period: Optional[str] = None
    company_name: Optional[str] = None


class ResearchAnswer(BaseModel):
    status: AnswerStatus
    answer_text: str
    claims: list[Claim] = Field(default_factory=list)


class ResearchPlan(BaseModel):
    task_type: TaskType
    needs_retrieval: bool = True
    needs_financial: bool = False
    needs_risk: bool = False
    needs_comparison: bool = False
    metrics: list[str] = Field(default_factory=list)
    periods: list[str] = Field(default_factory=list)
    companies: list[str] = Field(default_factory=list)
    subtasks: list[str] = Field(default_factory=list)
    queries: list[str] = Field(default_factory=list)
    used_llm: bool = False


class MetricScore(BaseModel):
    name: str
    score: Optional[float] = None
    applicable: bool = True
    detail: str = ""


class EvaluationResult(BaseModel):
    metrics: list[MetricScore]
    overall_score: float
    threshold: float
    hard_failures: list[str] = Field(default_factory=list)
    unsupported_claims: list[str] = Field(default_factory=list)
    validation_failures: list[str] = Field(default_factory=list)
    feedback: str
    passed: bool
    judge_used: bool = False
    judge_is_estimate: bool = True
    judge_error: Optional[str] = None


class AgentEvent(BaseModel):
    agent: str
    status: AgentStatus
    started_at: str
    finished_at: str
    duration_ms: int
    detail: str = ""
    parallel_group: Optional[str] = None


class AttemptRecord(BaseModel):
    attempt: int
    evaluation: EvaluationResult
    duration_ms: int
    feedback_in: str = ""
    answer_status: AnswerStatus


class RunRecord(BaseModel):
    run_id: str
    owner_id: str
    question: str
    document_ids: list[str]
    status: AnswerStatus
    plan: ResearchPlan
    answer: ResearchAnswer
    evaluation: EvaluationResult
    agents: list[AgentEvent]
    attempts: list[AttemptRecord]
    evidence: list[Evidence]
    calculations: list[Calculation]
    risks: list[RiskFinding]
    figures: list[Figure]
    rule_version: str
    started_at: str
    finished_at: str
    duration_ms: int
    retrieval_count: int
    llm_calls: int = 0
    prompt_tokens: Optional[int] = None
    completion_tokens: Optional[int] = None
    estimated_cost_usd: Optional[str] = None
    failure_reasons: list[str] = Field(default_factory=list)

    def public_dict(self) -> dict[str, Any]:
        """API payload. Omits hidden model reasoning because none is stored."""
        return self.model_dump(mode="json")
