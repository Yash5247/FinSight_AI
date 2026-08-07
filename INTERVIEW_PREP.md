# FinSight AI — Complete Interview Preparation Guide

**Project:** FinSight AI – Financial Report RAG Assistant  
**GitHub:** https://github.com/Yash5247/FinSight_AI  
**Type:** Full-Stack AI / RAG Application  
**Print this document and revise before your interview.**

---

# TABLE OF CONTENTS

1. Elevator Pitch (30 seconds / 2 minutes)
2. Problem Statement & Motivation
3. Solution Overview
4. Complete Tech Stack (What + Why)
5. System Architecture
6. End-to-End Data Flow
7. RAG Explained in Depth
8. Backend Deep Dive
9. Frontend Deep Dive
10. API Design
11. Database / Vector Store Design
12. Deployment Architecture
13. Security, Errors & Production Concerns
14. Design Decisions & Trade-offs
15. Challenges Faced & How You Solved Them
16. Possible Improvements (Shows Senior Thinking)
17. Common Interview Q&A
18. Live Demo Script
19. Resume Bullets & Closing Lines
20. Quick Revision Cheat Sheet

---

# 1. ELEVATOR PITCH

## 30-Second Version (Memorize This)

> FinSight AI is a full-stack RAG application that lets users upload company annual reports as PDFs and ask natural language questions. It extracts text, chunks it, creates embeddings with OpenAI, stores them in Pinecone, retrieves relevant passages, and generates answers with GPT that include page-level citations. The frontend is React with TypeScript; the backend is FastAPI, deployed on Vercel and Render.

## 2-Minute Version

> Corporate annual reports are often 100+ pages. Analysts waste time searching for revenue, risks, dividends, and management commentary. Generic ChatGPT-style tools can invent numbers and cannot prove where an answer came from.
>
> I built FinSight AI to solve that with a proper Retrieval-Augmented Generation pipeline. Users upload a PDF; the backend extracts text with PyPDF, splits it into overlapping chunks, embeds them with OpenAI’s `text-embedding-3-small`, and stores vectors in Pinecone. When the user asks a question, we retrieve the top-K most similar chunks, pass them as context to GPT-4o-mini with a strict system prompt, and return an answer plus citations with source filename, page number, and excerpt.
>
> Architecturally it is modular: React + Vite frontend, FastAPI backend with separate PDF, embedding, Pinecone, and RAG services. It is deployed with Docker support — frontend on Vercel, backend on Render — with CORS, health checks, structured logging, and clear error handling.

---

# 2. PROBLEM STATEMENT & MOTIVATION

## Business Problem

| Pain Point | Why It Matters |
|------------|----------------|
| Annual reports are huge (often 100–300 pages) | Manual search is slow and error-prone |
| Financial figures must be accurate | Wrong numbers → bad investment decisions |
| Generic LLMs hallucinate | Invented revenue / risk data is dangerous |
| No provenance | Analysts need “where did this number come from?” |

## Technical Problem

- Plain LLMs do not know private/uploaded documents
- Fine-tuning on every report is expensive and impractical
- Keyword search (like Ctrl+F) misses semantic matches (“top line” vs “revenue”)

## Why RAG?

RAG = **Retrieval-Augmented Generation**

Instead of asking the LLM to “remember” the report, we:

1. Retrieve relevant text from the document
2. Give that text as context to the LLM
3. Ask it to answer **only** from that context

This reduces hallucination and enables citations.

---

# 3. SOLUTION OVERVIEW

## What the User Sees

1. **Home** — Landing page explaining the product
2. **Upload** — Drag-and-drop PDF annual report
3. **Chat** — Ask questions; get answers with verified sources

## What Happens Under the Hood (7 Stages)

| # | Stage | Technology |
|---|-------|------------|
| 1 | Upload PDF | React FormData → FastAPI `/upload` |
| 2 | Extract text | PyPDF |
| 3 | Chunk text | LangChain `RecursiveCharacterTextSplitter` |
| 4 | Embed chunks | OpenAI `text-embedding-3-small` |
| 5 | Store vectors | Pinecone |
| 6 | Retrieve relevant chunks | Pinecone similarity search |
| 7 | Generate answer + citations | GPT-4o-mini via LangChain |

## Target Documents

Examples: TCS, Infosys, Reliance Industries, HDFC Bank annual reports.

---

# 4. COMPLETE TECH STACK (WHAT + WHY)

## Frontend

| Technology | Role | Why Used |
|------------|------|----------|
| **React 18** | UI library | Component-based UI, industry standard, large ecosystem |
| **TypeScript** | Typed JavaScript | Catches bugs at compile time; impresses interviewers |
| **Vite** | Build tool / Dev server | Faster than CRA; modern ESM-based tooling |
| **React Router** | Client-side routing | Multi-page feel (Home / Upload / Chat) without full reloads |
| **Framer Motion** | Animations | Professional UI polish (fade-in, hover motions) |
| **Lucide React** | Icons | Clean, consistent icon set |
| **CSS (custom)** | Styling | Full control; glassmorphism / dark fintech theme without heavy UI libs |

**Why not Next.js?**  
Vite + React SPA is simpler for a pure client app talking to a separate FastAPI API. Next.js would add SSR complexity we did not need.

**Why TypeScript?**  
API responses (citations, upload result) have fixed shapes. Types prevent runtime mistakes and show production discipline.

---

## Backend

| Technology | Role | Why Used |
|------------|------|----------|
| **Python 3.11** | Language | Best ecosystem for AI/ML and LangChain |
| **FastAPI** | Web framework | Async, fast, automatic OpenAPI docs, Pydantic validation |
| **Uvicorn** | ASGI server | Production server for FastAPI |
| **Pydantic / pydantic-settings** | Validation & config | Type-safe request/response models and env loading |
| **python-multipart** | File uploads | Required for PDF upload endpoints |
| **PyPDF** | PDF text extraction | Lightweight, pure Python PDF text reader |

**Why FastAPI over Flask/Django?**

- Native async support (good for I/O-bound OpenAI/Pinecone calls)
- Automatic `/docs` Swagger UI — great for demos
- First-class Pydantic integration
- High performance and modern Python typing

---

## AI / RAG Layer

| Technology | Role | Why Used |
|------------|------|----------|
| **LangChain** | Orchestration | Standard RAG abstractions: splitters, prompts, chains |
| **LangChain-OpenAI** | LLM + embeddings wrapper | Clean interface to OpenAI models |
| **LangChain-Pinecone** | Vector store integration | Connect LangChain Documents to Pinecone |
| **OpenAI Embeddings** (`text-embedding-3-small`) | Convert text → vectors | High quality, cheap, 1536 dimensions |
| **OpenAI Chat** (`gpt-4o-mini`) | Answer generation | Strong reasoning, low cost, low latency |
| **Pinecone** | Vector database | Managed serverless vector search; no infra to maintain |

**Why OpenAI (not open-source local models)?**

- Reliable quality for interview demos
- No GPU server needed
- Easy deployment on free/cheap cloud tiers
- Industry-standard for production RAG prototypes

**Why Pinecone (not FAISS / Chroma)?**

| Option | Pros | Cons |
|--------|------|------|
| **FAISS** | Free, local | Not a managed DB; harder to deploy across machines |
| **Chroma** | Easy locally | Persistence/hosting less mature for cloud demos |
| **Pinecone** | Managed, serverless, scalable | Needs API key / free tier limits |

For a deployable portfolio app, Pinecone is the cleaner production story.

---

## DevOps / Deployment

| Technology | Role | Why Used |
|------------|------|----------|
| **Docker** | Containerization | Reproducible backend environment |
| **docker-compose** | Multi-service local run | One command to start stack |
| **Vercel** | Frontend hosting | Perfect for Vite/React SPAs; free tier |
| **Render** | Backend hosting | Easy Python web services; free tier |
| **GitHub** | Source control | Collaboration + CI-ready |

---

## Supporting Concepts (Say These Words in Interviews)

- **REST API**
- **CORS**
- **Environment variables / 12-factor config**
- **Health checks**
- **Structured logging**
- **Modular / layered architecture**
- **Type hints**
- **Error handling with custom exceptions**
- **Cold starts (serverless / free tier)**
- **API proxy (Vercel rewrites)**

---

# 5. SYSTEM ARCHITECTURE

## High-Level Diagram (Describe This Verbally)

```
┌─────────────────────────────────────────────────────────────┐
│                     USER (Browser)                          │
│              React SPA on Vercel                            │
│         Home | Upload | Chat + Citations                    │
└──────────────────────────┬──────────────────────────────────┘
                           │ HTTPS
                           │ /api/* (Vercel rewrite proxy)
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                 FastAPI Backend (Render)                    │
│  Routes: /health  /upload  /chat                            │
│  Services: PDF | Embedding | Pinecone | RAG                 │
└──────────┬───────────────────────────────┬──────────────────┘
           │                               │
           ▼                               ▼
   ┌───────────────┐               ┌──────────────────┐
   │  OpenAI API   │               │  Pinecone Index  │
   │  Embeddings   │               │  Vector Search   │
   │  GPT-4o-mini  │               │  finsight-reports│
   └───────────────┘               └──────────────────┘
```

## Backend Folder Structure (Modular Architecture)

```
backend/
  app/
    main.py              → FastAPI app, CORS, exception handlers, lifespan
    config.py            → Settings from environment variables
    logging_config.py    → Structured logging
    routes/
      health.py          → GET /health
      upload.py          → POST /upload
      chat.py            → POST /chat
    services/
      pdf_service.py     → Validate + extract PDF text
      embedding_service.py → OpenAI embeddings wrapper
      pinecone_service.py  → Index + similarity search
      rag_service.py     → Retrieve + generate + cite
      container.py       → Lazy service initialization
    models/
      schemas.py         → Pydantic request/response models
    core/
      exceptions.py      → Custom error types
      configuration.py   → Missing-env configuration errors
```

**Interview line:**  
> “I used a modular service-oriented layout so routes stay thin and business logic lives in services. That makes testing and swapping providers (e.g., different vector DB) easier.”

---

# 6. END-TO-END DATA FLOW

## A) Upload Flow

```
User drops PDF
    → Frontend FormData POST /upload
    → FastAPI validates file (PDF, size ≤ 25MB)
    → PyPDF extracts text per page
    → Detect company name (filename / first pages heuristics)
    → RecursiveCharacterTextSplitter → chunks (size 1000, overlap 200)
    → OpenAI embeddings for each chunk
    → Upsert vectors + metadata into Pinecone
    → Return { document_id, page_count, chunk_count, company_name }
```

### Metadata Stored with Each Chunk

- `document_id` — UUID to scope searches to one report
- `source` — filename
- `page` — page number
- `company_name` — e.g. TCS
- `chunk_index` — position in document

## B) Chat Flow

```
User asks: "What was total revenue?"
    → Frontend POST /chat { question, document_id? }
    → Embed the question with same embedding model
    → Pinecone similarity search (top_k = 5), optional filter by document_id
    → Build context string from retrieved chunks
    → LangChain prompt (system + human) → GPT-4o-mini
    → Build citations from chunk metadata (source, page, excerpt, score)
    → Return { answer, citations[] }
```

## C) Why Chunk Overlap?

Chunk size **1000**, overlap **200**:

- Keeps chunks within embedding model practical length
- Overlap preserves sentences that would otherwise be cut at boundaries
- Improves retrieval when answer spans two adjacent chunks

---

# 7. RAG EXPLAINED IN DEPTH

## Definition

**RAG (Retrieval-Augmented Generation)** combines:

1. **Information Retrieval** (find relevant documents)
2. **Generation** (LLM writes the answer)

## Why Not Fine-Tuning?

| Approach | Pros | Cons |
|----------|------|------|
| Fine-tuning | Model “learns” domain | Costly, slow, hard to update per new PDF |
| Long context dump | Simple | Token limits, cost, noise |
| **RAG** | Grounded, citable, updatable | Needs good chunking + retrieval |

## Core RAG Formula (Say This)

> Query → Embed → Retrieve top-K similar chunks → Stuff into prompt → Generate answer constrained by context.

## Similarity Search

- Embeddings map text to vectors in high-dimensional space
- Cosine similarity measures semantic closeness
- “Revenue growth” matches passages about “top-line increase” even without exact words

## Prompt Design Principles Used

System prompt instructs the model to:

1. Answer **only** from provided context
2. Admit when information is missing
3. Use financial terminology carefully
4. Prefer numbers exactly as stated in the report

**Interview line:**  
> “Grounding the LLM with retrieved context and a strict system prompt is the main anti-hallucination strategy.”

## Citations

Each citation includes:

- Source filename
- Page number
- Text excerpt
- Similarity score (optional display)

This proves answers are audit-friendly — critical for finance use cases.

---

# 8. BACKEND DEEP DIVE

## FastAPI App Lifecycle

On startup (`lifespan`):

1. Load settings from environment
2. Configure logging
3. Check if API keys exist (degraded mode if missing)
4. Bind to `PORT` (Render injects this)

Services (OpenAI / Pinecone) are initialized **lazily** via a service container so the process can start and expose `/health` even before keys are perfect — important for cloud deploys.

## Configuration (`pydantic-settings`)

Environment-driven config (12-factor app style):

- `OPENAI_API_KEY`
- `PINECONE_API_KEY`
- `PINECONE_INDEX_NAME` (default `finsight-reports`)
- `PINECONE_CLOUD` / `PINECONE_REGION` (defaults `aws` / `us-east-1`)
- `CORS_ORIGINS`
- `CHUNK_SIZE`, `CHUNK_OVERLAP`, `TOP_K`
- `EMBEDDING_MODEL`, `CHAT_MODEL`

**Never hardcode secrets.** Keys live only in Render / local `.env`.

## Custom Exceptions

| Exception | HTTP Status | Meaning |
|-----------|-------------|---------|
| `PDFProcessingError` | 400 | Bad/empty/scanned PDF |
| `DocumentNotFoundError` | 404 | Unknown `document_id` |
| `VectorStoreError` | 502 | Pinecone failure |
| `RAGError` | 502 | Generation failure |
| `ConfigurationError` | 503 | Missing API keys |
| `FinSightError` | 500 | Unexpected errors |

## Logging

Structured logs with timestamp, level, module, message — useful for debugging Render logs during interviews/demos.

## PDF Service Highlights

- Max size: 25 MB
- Reject non-PDF
- Extract page-wise text
- Fail clearly if PDF is scanned/image-only (no extractable text)
- Heuristic company detection from filename/content (TCS, Infosys, etc.)

## Pinecone Service Highlights

- Auto-creates serverless index if missing (dimension **1536** for `text-embedding-3-small`)
- Metric: **cosine**
- Filters by `document_id` when chatting about one report
- Stores rich metadata for citations

## RAG Service Highlights

- Builds numbered context blocks with source/page headers
- Deduplicates similar excerpts in citations
- Temperature low (`0.1`) for more factual answers

---

# 9. FRONTEND DEEP DIVE

## Pages

| Route | Purpose |
|-------|---------|
| `/` | Marketing/landing — features, workflow, tech stack |
| `/upload` | PDF upload + indexing feedback |
| `/chat` | Q&A with document scope + citations |

## State Management

- **DocumentContext** — stores uploaded docs and active `document_id`
- **ApiStatusContext** — tracks API health (online / offline / waking / degraded)

No Redux needed — local React context is enough for this app size.

## UX Details Worth Mentioning

- Drag-and-drop upload
- Suggested questions in chat
- Typing indicator while waiting for LLM
- Citation cards under each answer
- API status banner (especially for Render cold starts)
- Responsive layout for mobile/desktop

## How Frontend Talks to Backend

Production strategy:

1. Browser calls **same origin** `/api/...`
2. Vercel rewrite proxies to Render backend
3. Avoids many CORS headaches

Locally, Vite proxy maps `/api` → `http://localhost:8000`.

---

# 10. API DESIGN

## Endpoints

### `GET /health`

Purpose: Liveness + configuration check for Render / frontend banner.

Sample response:

```json
{
  "status": "ok",
  "version": "1.0.0",
  "environment": "production",
  "pinecone_index": "finsight-reports",
  "configured": true,
  "missing_env": []
}
```

### `POST /upload`

- Content-Type: `multipart/form-data`
- Fields: `file` (PDF), optional `company_name`
- Returns: `document_id`, counts, message

### `POST /chat`

Body:

```json
{
  "question": "What was the total revenue?",
  "document_id": "optional-uuid"
}
```

Response:

```json
{
  "answer": "...",
  "citations": [
    {
      "source": "tcs-annual-report.pdf",
      "page": 42,
      "excerpt": "Total revenue for FY24 was...",
      "score": 0.12
    }
  ],
  "document_id": "..."
}
```

## Why These Three Endpoints Are Enough

Minimal surface area for a focused product: health, ingest, query. Easy to explain and secure later with auth.

Interactive docs available at `/docs` (Swagger) — good for live interview demos.

---

# 11. DATABASE / VECTOR STORE DESIGN

## Important Clarification for Interviewers

> “There is no traditional SQL database for documents. The primary storage is a **vector database** (Pinecone). Document text lives as chunk embeddings with metadata.”

## Index Specs

| Setting | Value | Why |
|---------|-------|-----|
| Dimension | 1536 | Matches `text-embedding-3-small` |
| Metric | cosine | Standard for semantic similarity |
| Type | Serverless | No cluster management |
| Name | `finsight-reports` | App default |

## What a Vector Row Conceptually Contains

- Embedding vector (1536 floats)
- Metadata: document_id, source, page, company_name, chunk_index
- Original chunk text (via LangChain document storage path)

## Filtering

Chat can search:

- **All documents** (no filter)
- **One document** (`document_id` metadata filter)

---

# 12. DEPLOYMENT ARCHITECTURE

## Split Hosting

| Layer | Platform | Why |
|-------|----------|-----|
| Frontend | **Vercel** | Optimized for static/SPA React apps |
| Backend | **Render** | Simple Python web service hosting |

## Critical Deployment Details

1. **Render `PORT`** — platform injects `PORT`; app must bind to it  
2. **CORS** — allow Vercel origin + regex for `*.vercel.app`  
3. **Env vars** — secrets only on Render/Vercel dashboards  
4. **Cold start** — Render free tier sleeps; first request may take 30–60s  
5. **Vercel proxy** — `/api/:path*` → Render URL in `vercel.json`

## Docker

- Backend Dockerfile for reproducible builds
- Optional frontend nginx container
- Useful if interviewer asks about containerization

---

# 13. SECURITY, ERRORS & PRODUCTION CONCERNS

## What You Implemented

- Env-based secrets (not committed)
- CORS restrictions
- File type + size validation
- Structured API errors
- Health endpoint for monitoring
- Lazy init / degraded mode when keys missing

## What You Should Admit Is Future Work

- User authentication (JWT / OAuth)
- Per-user document isolation
- Rate limiting
- Virus scanning for uploads
- Encryption at rest policies
- Observability (Sentry, metrics)
- Role-based access for enterprise

**Interview tip:** Mentioning future hardening shows maturity.

---

# 14. DESIGN DECISIONS & TRADE-OFFS

## Decision 1: RAG over Fine-Tuning

**Chose RAG** because new PDFs must be usable immediately without retraining.

## Decision 2: Managed Vector DB (Pinecone)

**Chose Pinecone** for deployability and interview clarity over local FAISS.

## Decision 3: GPT-4o-mini over GPT-4o

**Chose mini** for cost/latency while keeping strong quality for grounded Q&A.

## Decision 4: Modular FastAPI Services

Keeps routes thin; business logic testable and replaceable.

## Decision 5: Citations as First-Class Feature

Finance use case demands provenance — citations are not optional UI polish.

## Decision 6: Vercel Proxy

Avoids flaky browser CORS issues and simplifies frontend env setup.

---

# 15. CHALLENGES FACED & HOW YOU SOLVED THEM

Use these stories — interviewers love real debugging.

## Challenge 1: Render Crash — Missing Pinecone Key

**Symptom:** App exited on startup; “No open ports detected”.  
**Cause:** Pinecone client initialized without API key during lifespan.  
**Fix:** Lazy service container + degraded `/health` reporting missing env vars.

## Challenge 2: Frontend “Backend not reachable”

**Symptom:** Browser could not call Render from Vercel.  
**Cause:** CORS / cold start / direct cross-origin fetch.  
**Fix:** Vercel rewrite proxy + retry/wake-up logic + status banner.

## Challenge 3: Scanned PDFs

**Symptom:** Upload succeeds as PDF but no text.  
**Fix:** Explicit error: no extractable text (OCR not in MVP).

## Challenge 4: Environment Confusion (Pinecone cloud/region)

**Symptom:** Users looked for “AWS” inside Pinecone UI.  
**Fix:** Document that `PINECONE_CLOUD=aws` and `PINECONE_REGION=us-east-1` are Render env defaults, not copied from Pinecone dashboard.

---

# 16. POSSIBLE IMPROVEMENTS (SENIOR SIGNAL)

If asked “What would you do next?”:

1. **OCR pipeline** (Tesseract / AWS Textract) for scanned reports  
2. **Hybrid search** (keyword BM25 + vector) for exact figure lookups  
3. **Re-ranking** (cross-encoder) after top-K retrieval  
4. **Multi-document comparison** (“Compare TCS vs Infosys revenue growth”)  
5. **Auth + multi-tenant storage**  
6. **Streaming responses** (SSE) for chat UX  
7. **Eval harness** (faithfulness / citation accuracy metrics)  
8. **Caching** frequent queries  
9. **Async background indexing** for large PDFs (Celery / RQ)  
10. **Table-aware parsing** (financial tables are hard for plain text extractors)

---

# 17. COMMON INTERVIEW Q&A

## Q1. What is RAG?

**A:** Retrieval-Augmented Generation. Retrieve relevant external context, then generate an answer conditioned on that context so the model stays grounded and up to date.

## Q2. Why embeddings?

**A:** Embeddings convert text into dense vectors that capture meaning. Similar meanings land near each other, enabling semantic search beyond keywords.

## Q3. What is a vector database?

**A:** A database optimized to store high-dimensional vectors and run nearest-neighbor similarity search at scale. We use Pinecone.

## Q4. How do you reduce hallucinations?

**A:**

1. Retrieve evidence first  
2. Constrain prompt to use only context  
3. Return citations  
4. Say “not found” when context is insufficient  
5. Use low temperature  

## Q5. Why chunk documents?

**A:** Whole PDFs exceed context windows and dilute relevance. Chunking creates searchable units; overlap preserves boundary context.

## Q6. Difference between embedding model and chat model?

**A:** Embedding model maps text → vectors for search. Chat model generates natural language answers from prompts + retrieved context.

## Q7. Why FastAPI?

**A:** Async performance, automatic validation/docs, excellent typing support, ideal for API backends.

## Q8. How would you scale this?

**A:**

- Background workers for indexing  
- Horizontal API replicas  
- Pinecone scales managed side  
- CDN for frontend  
- Rate limits + queues for uploads  
- Cache embeddings/answers for repeated queries  

## Q9. How do you secure uploads?

**A (current + planned):** Validate type/size now; later add auth, malware scan, signed URLs, virus checks, per-user isolation.

## Q10. SQL vs Vector DB here?

**A:** SQL is great for structured rows (users, billing). Semantic document Q&A needs vector similarity — hence Pinecone. You can combine both in a fuller system.

## Q11. What is cosine similarity?

**A:** A measure of angle between two vectors. Closer to 1 means more similar direction (semantics), independent of magnitude.

## Q12. Explain your project architecture in one breath.

**A:** React client → FastAPI API → PDF extract/chunk → OpenAI embeddings → Pinecone retrieve → GPT answer with citations.

---

# 18. LIVE DEMO SCRIPT (5 MINUTES)

1. Open landing page — explain problem + stack badges  
2. Open `/docs` on backend — show professional API  
3. Upload a short annual report PDF  
4. Show success: pages + chunks indexed  
5. Chat: ask “What was the total revenue?”  
6. Point to citations (page + excerpt)  
7. Ask a second question: “Key risk factors?”  
8. Mention deployment: Vercel + Render + Pinecone + OpenAI  

**If Render is sleeping:** open `/health` first, wait for JSON, then demo.

---

# 19. RESUME BULLETS & CLOSING LINES

## Resume Bullets

- Built **FinSight AI**, a full-stack RAG platform for querying corporate annual reports with citation-backed answers.  
- Implemented PDF ingestion, recursive chunking, OpenAI embeddings, and Pinecone semantic retrieval using LangChain.  
- Designed modular **FastAPI** services with typed schemas, structured logging, and production error handling.  
- Developed responsive **React + TypeScript** UI (upload, chat, citations) and deployed frontend/backend on **Vercel/Render**.

## Closing Line If Interviewer Asks “Any Questions for Us?”

> “I’m especially interested in how your team evaluates RAG quality in production — do you use automated faithfulness metrics, human review, or both?”

(This signals you think beyond tutorials.)

---

# 20. QUICK REVISION CHEAT SHEET

Print this last page separately if needed.

## One-Line Project

Full-stack RAG app for annual-report Q&A with citations.

## Stack

React, TypeScript, Vite, FastAPI, LangChain, OpenAI, Pinecone, Docker, Vercel, Render.

## Pipeline

Upload → Extract → Chunk → Embed → Store → Retrieve → Generate → Cite.

## Key Numbers

- Chunk size: **1000**
- Overlap: **200**
- Top-K: **5**
- Embedding dims: **1536**
- Max PDF: **25 MB**
- Models: **text-embedding-3-small**, **gpt-4o-mini**

## APIs

`GET /health` · `POST /upload` · `POST /chat`

## Magic Words to Use

RAG, embeddings, vector database, cosine similarity, hallucination reduction, citations, modular architecture, CORS, cold start, environment config, async FastAPI, semantic search.

## Honest Limitations

No OCR for scanned PDFs yet; free-tier cold starts; no auth/multi-tenant yet.

---

# APPENDIX A — GLOSSARY

| Term | Meaning |
|------|---------|
| **LLM** | Large Language Model |
| **Token** | Piece of text the model processes |
| **Embedding** | Numeric vector representing meaning |
| **Chunk** | Segment of document text |
| **Top-K** | Number of nearest chunks retrieved |
| **Hallucination** | Model invents facts not in sources |
| **CORS** | Browser security for cross-origin HTTP |
| **ASGI** | Async server interface used by FastAPI/Uvicorn |
| **Serverless index** | Managed vector index without running servers yourself |
| **Cold start** | Delay when a slept free-tier service wakes |

---

# APPENDIX B — HOW TO ANSWER “WALK ME THROUGH YOUR CODE”

Suggested order:

1. Start at frontend Upload button → API client  
2. Jump to FastAPI `upload` route  
3. PDF service extract  
4. Pinecone service chunk + embed + upsert  
5. Chat route → RAG service retrieve + prompt + cite  
6. Frontend renders answer + citation cards  

This shows you understand the whole request path, not only UI or only ML.

---

# APPENDIX C — SAMPLE WHITEBOARD EXPLANATION

Write on board:

```
PDF → Text → Chunks → Embeddings → Pinecone
                                      ↑
User Question → Embed → Similarity Search
                                      ↓
                         Context + Prompt → LLM → Answer + Citations
```

Then narrate each arrow.

---

# FINAL PRE-INTERVIEW CHECKLIST

- [ ] I can explain RAG without notes  
- [ ] I can draw the architecture from memory  
- [ ] I know why each major library was chosen  
- [ ] I can describe upload and chat flows  
- [ ] I know limitations and next improvements  
- [ ] Demo URLs ready (frontend + `/health` + `/docs`)  
- [ ] GitHub repo link ready  
- [ ] I practiced the 30-second and 2-minute pitches out loud  

---

**Good luck. You built a real end-to-end AI system — explain the pipeline confidently, own the trade-offs, and emphasize citations + production deployment.**

*— End of Interview Prep Guide —*
