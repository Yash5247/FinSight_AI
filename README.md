# FinSight AI

### Financial report RAG with verified calculations and quality gates

[![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=white)](https://react.dev)
[![FastAPI](https://img.shields.io/badge/FastAPI-Python-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C)](https://langchain.com)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?logo=openai&logoColor=white)](https://openai.com)
[![Pinecone](https://img.shields.io/badge/Pinecone-Vector_DB-000000)](https://pinecone.io)

**Live Demo:** Frontend on Vercel · Backend on Render (`https://finsight-ai-iw2a.onrender.com`)

The checked-in benchmark is a **synthetic fixture run**. Live model APIs were not called for those numbers. See [Benchmark](#benchmark).

> **Upload/Chat not working?** See **[SETUP_GUIDE.md](./SETUP_GUIDE.md)** (beginner-friendly) or **[DEPLOYMENT.md](./DEPLOYMENT.md)**

**Repository:** [github.com/Yash5247/FinSight_AI](https://github.com/Yash5247/FinSight_AI)

---

## Overview

**FinSight AI** is a full-stack **Retrieval-Augmented Generation (RAG)** application that transforms static corporate annual reports into an interactive financial intelligence platform. Users upload PDF reports from companies like **TCS, Infosys, Reliance Industries, and HDFC Bank**, then ask natural language questions and receive **citation-backed answers** grounded in the source documents.

This project demonstrates end-to-end AI engineering — from document ingestion and vector search to production deployment — making it ideal for **portfolio showcases, technical interviews, and placement discussions**.

---

## Problem Statement

Financial analysts, investors, and students spend hours manually searching through 100+ page annual reports to find revenue figures, risk disclosures, dividend data, and management commentary. Generic LLM chatbots hallucinate numbers and cannot cite sources — making them unreliable for financial decision-making.

---

## Solution

FinSight AI implements a **production RAG pipeline** that:

1. **Extracts** text from uploaded PDF annual reports
2. **Chunks** documents with semantic-aware splitting
3. **Embeds** content using OpenAI `text-embedding-3-small`
4. **Stores** vectors in Pinecone for fast similarity search
5. **Retrieves** the most relevant passages for each user query
6. **Generates** answers with GPT-4o-mini strictly grounded in retrieved context
7. **Cites** exact source pages and excerpts for every response

---

## Key Highlights (For Recruiters)

| Area | Implementation |
|------|----------------|
| **Frontend** | React 18, TypeScript, Vite, Framer Motion animations, responsive glassmorphism UI |
| **Backend** | FastAPI with modular service architecture, Pydantic validation, structured logging |
| **AI / ML** | Owner-scoped RAG, BM25 plus Pinecone fusion, deterministic ratios, quality gate, bounded retries |
| **Storage** | Pinecone for vectors, SQLite for ownership, runs, and rule proposals |
| **DevOps** | Docker, GitHub Actions, Vercel, Render |
| **Best Practices** | Type hints, error handling, CORS, environment-based config, API documentation |

---

## Architecture

```mermaid
flowchart TB
    subgraph Client["Frontend — React + Vite"]
        Home[Landing Page]
        Upload[PDF Upload]
        Chat[Chat]
        Research[Research]
    end

    subgraph API["Backend — FastAPI"]
        Routes[REST API]
        PDF[PDF Service]
        RAG[RAG Service]
        Vector[Pinecone Service]
    end

    subgraph AI["AI Layer"]
        OpenAI_E[OpenAI Embeddings]
        OpenAI_C[GPT-4o-mini]
        Pinecone[(Pinecone Index)]
    end

    Upload -->|POST /upload| Routes
    Chat -->|POST /chat| Routes
    Routes --> PDF --> Vector
    Routes --> RAG --> Vector
    RAG --> OpenAI_C
    Vector --> OpenAI_E --> Pinecone
```

---

## Features

- **Smart PDF Ingestion** — Drag-and-drop upload with company auto-detection
- **Vector Indexing** — Automatic chunking, embedding, and Pinecone storage
- **Natural Language Q&A** — Ask about revenue, margins, risks, dividends, CEO messages
- **Source citations** — page, filename, and evidence id when a claim uses retrieved text
- **Verified research** — `/research` plans the question, retrieves, calculates ratios in Python, checks claims, and can retry twice
- **Session isolation** — `X-Owner-Token` limits upload, chat, and research to that caller's documents
- **Benchmark page** — reads `GET /benchmarks/latest` and labels fixture runs that did not call a live model

Chat (`POST /chat`) is unchanged in shape: `{ answer, citations, document_id }`. It now requires the owner header and will not search another user's vectors.

---

## Tech Stack

| Layer | Technologies |
|-------|-------------|
| Frontend | React 18, TypeScript, Vite, Framer Motion, Lucide Icons, React Router |
| Backend | Python 3.11, FastAPI, Uvicorn, Pydantic Settings |
| AI | LangChain, LangChain-OpenAI, LangChain-Pinecone, OpenAI API |
| Vector DB | Pinecone (Serverless) |
| PDF | PyPDF |
| Deployment | Docker, Vercel (frontend), Render (backend) |

---

## Project Structure

```
FinSight/
├── frontend/          # React SPA — landing, upload, chat
│   ├── src/
│   │   ├── components/    # Pages + UI components
│   │   ├── api/           # HTTP client
│   │   └── context/       # Document state
│   ├── Dockerfile
│   └── vercel.json
├── backend/           # FastAPI RAG backend
│   ├── app/
│   │   ├── routes/        # /health, /upload, /chat
│   │   ├── services/      # PDF, embedding, Pinecone, RAG
│   │   ├── models/        # Pydantic schemas
│   │   └── core/          # Exceptions
│   ├── Dockerfile
│   └── render.yaml
└── README.md
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Service health check |
| `POST` | `/upload` | Upload PDF, index in Pinecone |
| `POST` | `/chat` | Cited answer. Requires `X-Owner-Token`. |
| `POST` | `/research` | Planned research run with evaluation |
| `GET` | `/research/history` | This session's runs |
| `GET` | `/research/{run_id}` | Full run |
| `GET` | `/research/{run_id}/status` | Status summary |
| `GET` | `/research/{run_id}/events` | SSE replay of stored agent events |
| `POST` | `/research/{run_id}/feedback` | Comment and optional rule proposal |
| `GET` | `/rules/proposals` | Pending and approved proposals |
| `POST` | `/rules/proposals/{id}/approve` | Activate an allowlisted override |
| `GET` | `/rules/proposals/{id}/export` | Markdown for review. Does not edit the repo. |
| `GET` | `/benchmarks/latest` | Last benchmark file, or a not-executed payload |

Interactive docs: `http://localhost:8000/docs`

---

## Quick Start

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env       # Add OPENAI_API_KEY, PINECONE_API_KEY
python run.py
```

### Frontend

```bash
cd frontend
npm install
copy .env.example .env         # VITE_API_URL=http://localhost:8000
npm run dev
```

Open **http://localhost:5173**

---

## Deployment

### Frontend → Vercel

1. Import [FinSight_AI](https://github.com/Yash5247/FinSight_AI) on Vercel
2. Set **Root Directory** to `frontend`
3. Add env: `VITE_API_URL=https://your-backend.onrender.com`
4. Deploy

### Backend → Render

1. Create Web Service from GitHub repo
2. Set **Root Directory** to `backend`
3. Add env vars from `backend/.env.example`
4. Set `CORS_ORIGINS` to your Vercel URL
5. Deploy
6. Optional: mount a disk and set `SQLITE_PATH` so research history survives restarts

---

## Environment Variables

**Backend:** `OPENAI_API_KEY`, `PINECONE_API_KEY`, `PINECONE_INDEX_NAME`, `CORS_ORIGINS`

**Frontend:** `VITE_API_URL`

See `backend/.env.example` and `frontend/.env.example` for full list.

On Render, set `SQLITE_PATH` to a persistent disk if you need run history after restart. Without that, history is local to the instance and can disappear.

## Testing
cd backend
python -m pytest -q
python -m benchmarks.run_benchmark
```

```bash
cd frontend
npm test
npm run lint
npm run build
```

## Benchmark

`backend/benchmarks/results/latest.json` was produced by `python -m benchmarks.run_benchmark` on 40 synthetic snippets. `live_api` is `not_executed`. Token totals are 0. These are not scores on real filings.

| Measure | Baseline | Verified pipeline |
|----------|----------|-------------------|
| Numeric accuracy (11 applicable cases) | 9.09% | 100% |
| Correct abstention | 0% | 100% |
| Citation precision | 73.33% | 100% |
| Retrieval recall | 52.5% | 96.67% |
| Injection rejection | 0% | 100% |
| Hard-failure handling | 0% | 100% |
| Expected text present | 52.94% | 88.24% |
| Mean latency | 0 ms | 3.67 ms |
| Mean retries | 0 | 0.2 |

The verified pipeline still misses some expected-text fixtures (88.24%) and does not retrieve every gold chunk (96.67%). Citation precision is averaged only over scores stored as floats; a few mismatch cases record `0` as an integer and are left out of that average. Do not quote these as accuracy on real filings.

## Files to read

- `backend/app/research/orchestrator.py` — routing, parallel agents, retries
- `backend/app/research/finance.py` — Decimal ratios
- `backend/app/research/evaluation.py` — weights and the pass rule
- `backend/app/research/verification.py` — hard failures
- `backend/app/services/pinecone_service.py` — owner filter
- `backend/rules/` — versioned rules
- `docs/ADR-001-orchestration.md` — why this is not LangGraph
- `docs/TECHNICAL_WALKTHROUGH.md` — failure path
- `docs/DEMO_SCRIPT.md` — three-minute walkthrough

## Known limitations

- Render's filesystem is ephemeral. SQLite history disappears on restart unless you attach a disk or move the repository to Postgres. Pinecone vectors remain, but without the SQLite owner row they are not returned.
- Documents uploaded before owner metadata cannot be searched until they are uploaded again.
- The planner is keyword-based. It will misread unusual wording.
- Tables and scanned PDFs are still weak. There is no OCR.
- `USE_LLM_JUDGE` defaults to false. Chat still calls the LLM; research ratios do not.
- Multi-company ratios in one bag of chunks can mix companies. The comparison case in the fixture set does not claim a single correct growth rate for that reason.
- No screenshots are checked in of the new research panels.

## Roadmap

- Accounts instead of a browser token
- OCR and table extraction
- Company-scoped calculations when several reports are selected
- A live benchmark on public filings, reported separately from the fixture file

---

**Yash** — Full-Stack AI Engineer

Built as a portfolio project demonstrating RAG architecture, modern React UI, and cloud-native deployment.

---

## License

MIT
