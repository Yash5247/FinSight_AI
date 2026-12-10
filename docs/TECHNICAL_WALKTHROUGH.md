# How a research run fails, checks claims, and retries

1. `POST /research` requires `X-Owner-Token`. Each `document_id` must belong to that token. Missing ids are rejected with 403. There is no search across other people's vectors.
2. `plan_query` labels the question. "What was revenue growth?" turns on the financial agent. "What risks are disclosed?" turns on the risk agent. A short factual question does neither. Financial questions also add the operand words (for example "net income" and "equity" for ROE) so both figures can be retrieved when the question itself does not name them.
3. Retrieval runs BM25 on SQLite chunks for that owner. If Pinecone is configured, those hits are fused with owner-filtered dense search. Evidence ids look like `documentId:chunkIndex`.
4. Lines that look like prompt injection are removed before a claim is written. The remaining sentence can still be cited.
5. Figures are parsed from the evidence text. Growth, margin, debt-to-equity, and ROE are computed in Python. A zero denominator or mixed currency, unit, statement, or period does not produce a made-up number.
6. The verifier checks that every non-uncertain claim points at a retrieved id and that a derived value matches the recomputed ratio.
7. The gate rescales weights when a metric does not apply. It passes only when the score is at least the configured threshold (85) and the hard-failure list is empty.
8. A failure is sent back as feedback. Retrieval can run again. After two retries the status is `unverified` or `abstained`. It is not marked `verified`.
9. The run row stores the plan, agent timings, attempts, scores, rule version, and token counts when a model was used. It does not store hidden chain-of-thought.

Reviewer comments are stored as text. A structured proposal can change only `evaluation.json` `threshold` or `retry_policy.json` `max_retries` (0–2), and only after `POST /rules/proposals/{id}/approve`. The export endpoint returns Markdown for a pull request. It does not edit the rule files or Python modules.
