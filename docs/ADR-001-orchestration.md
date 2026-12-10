# ADR 001 — Native orchestrator instead of LangGraph

## Status

Accepted for this repository.

## Context

The backend already pins LangChain 0.3.13, LangChain-OpenAI 0.2.14, and LangChain-Core 0.3.28. Chat still uses that stack. The research path needs typed state, conditional agents, asyncio, and tests that never call a model.

## Decision

Research runs through `ResearchOrchestrator` in plain Python. The planner is keyword rules, so a short factual question does not spend a planner LLM call. Financial and risk work run together with `asyncio.gather` only when the plan asks for both. Pinecone calls use `asyncio.to_thread`.

Ratio values come from `decimal.Decimal` functions. The default synthesizer only states figures and ratios that those functions and the retrieved text support. `USE_LLM_JUDGE` is off unless set. A judge score is averaged into a few metrics and cannot clear a hard failure.

## Consequences

- Quality checks are testable without API keys.
- Latency stays low on the fixture set because most steps are local. A judge or chat completion adds a network call and cost.
- The tradeoff is less flexible language than a free-form agent. Ambiguous questions can be mis-routed by the keyword planner.
- Adding LangGraph later would mean another dependency and a second way to run the same steps. The chat path can stay on LangChain either way.

## Quality, latency, and cost

- Stricter gates and retries improve refusal and citation checks. They add time when the first answer fails (at most two extra passes).
- Deterministic math avoids a model call for the number itself.
- Token cost is estimated from `rules/model_prices.json` only when token counts exist. The fixture benchmark records zero tokens because it does not call a model.
