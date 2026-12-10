# Audit before the research workflow

## What already worked

- FastAPI upload and chat, React/Vite UI, Pinecone indexing, page citations, Docker, Vercel and Render config.

## Weaknesses

- `similarity_search` could run with no document filter and therefore read every vector in the shared index.
- Chat and upload had no caller identity, so a document UUID was the only handle.
- Answers were a single LLM call. Numbers were not recomputed, and a failed answer could still be shown as a normal reply.
- PDF work and Pinecone calls blocked the event loop.
- There was no run history, rule version, or repeatable comparison against a naive baseline.

## Checklist

- [x] Owner token required for upload, chat, and research
- [x] Pinecone metadata and SQLite rows store `owner_id`
- [x] Dense search refuses a missing owner and filters by owner
- [x] Lexical BM25 over that owner's chunks, fused with dense hits when Pinecone is configured
- [x] Planner skips financial and risk agents when the question does not need them
- [x] Decimal calculations for growth, margin, debt-to-equity, and ROE
- [x] Quality gate with rescaled weights and hard failures
- [x] At most two retries, then `unverified` or `abstained`
- [x] Rule files validated on startup; proposals need an explicit approve call
- [x] SQLite run log
- [x] Synthetic 40-case benchmark, live APIs not called
- [x] Pytest and GitHub Actions
- [x] Research and benchmark screens on the existing UI

## Not done

- Per-user accounts beyond a browser token
- OCR, table parsing, and a hosted database for Render's ephemeral disk
- A live side-by-side benchmark against OpenAI on real filings
