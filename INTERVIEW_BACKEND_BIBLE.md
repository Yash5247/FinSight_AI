# YASH MATHUR — BACKEND INTERVIEW BIBLE
### APIs · Node/Express · FastAPI · Databases · Auth · Scale — Magma / FAANG Bar

**Goal:** One file so you can explain backend end-to-end — HTTP, REST, Node, FastAPI, SQL, Postgres/Supabase, auth, caching, reliability — and map every answer to **your** systems.

**Companions:**
- `INTERVIEW_MASTER_GUIDE.md` · `INTERVIEW_FRONTEND_BIBLE.md` · `INTERVIEW_DEVOPS_BIBLE.md` · `INTERVIEW_ML_AI_BIBLE.md` · `INTERVIEW_FINSIGHT.md`

**Your backend anchors:**
| Concept | Your proof |
|---------|------------|
| FastAPI modular services | FinSight routes + PDF/RAG/Pinecone services |
| Pydantic schemas / validation | Upload/chat request-response models |
| REST design | `/health`, `/upload`, `/chat` |
| Node.js + Express-style APIs | Pramana lead routing & integrations |
| PostgreSQL + Supabase | Pramana leads; Oceara roles/data |
| SQL extraction / analytics | Tata internship narrative |
| Env-based config / secrets | Render/Vercel/EC2 12-factor |
| Error handling & logging | FinSight custom exceptions + structured logs |
| Async I/O | FastAPI + OpenAI/Pinecone calls |
| File uploads | Multipart PDF ingest |
| Next.js API routes | Tata dashboard BFF (`/api/predictions`…) |

---

# TABLE OF CONTENTS

**PART A** — Interview Game Plan  
**PART B** — Backend Mental Model & Architecture  
**PART C** — HTTP, REST, APIs  
**PART D** — Node.js + Express  
**PART E** — Python + FastAPI (FinSight depth)  
**PART F** — Data Modeling & SQL / PostgreSQL  
**PART G** — AuthN/AuthZ, Security  
**PART H** — Caching, Queues, Async Patterns  
**PART I** — Reliability, Observability, Testing  
**PART J** — Backend System Design  
**PART K** — Your Projects Walkthroughs  
**PART L** — 150+ Q&A + Cheats + 14-Day Plan  

---

# PART A — INTERVIEW GAME PLAN

## A1. What backend interviews test

| Area | They want | How you win |
|------|-----------|-------------|
| HTTP/REST | Correct status codes, resources | Design clean APIs aloud |
| Language runtime | Event loop / async / GIL awareness | Accurate, not buzzwordy |
| DB | Schema, indexes, transactions, N+1 | Draw tables + queries |
| Auth | JWT/sessions, password hashing | Security trade-offs |
| Design | Scale reads/writes, bottlenecks | Clarify → design → trade-off |
| Debugging | Logs, errors, failure modes | FinSight/Pramana stories |

## A2. Answer template

> **Definition → How it works → Why used → Failure modes → How *I* used it → What I’d improve at scale**

## A3. Positioning line

> “I build production APIs in FastAPI and Node — modular services, validated schemas, Postgres/Supabase, and cloud deploys — including AI backends that call OpenAI/Pinecone safely from the server.”

---

# PART B — BACKEND MENTAL MODEL

## B1. What a backend does
1. Accept requests  
2. Authenticate/authorize  
3. Validate input  
4. Business logic  
5. Read/write data stores  
6. Call other services  
7. Return response  
8. Log/monitor  

## B2. Layered architecture (say this)

```
Client
  → API routes / controllers   (thin)
  → Services / domain logic    (business rules)
  → Repositories / clients     (DB, S3, OpenAI)
  → Database / external APIs
```

**FinSight:** routes thin; `pdf_service`, `rag_service`, `pinecone_service` hold logic.

## B3. Monolith vs microservices
| Monolith | Microservices |
|----------|---------------|
| Simple deploy/debug | Independent scale |
| Fine for most startups | Network complexity, ops cost |

**Say:** Start modular monolith; split when team/scale demand.

## B4. Sync request path vs background work
- Sync: user waits (chat answer)  
- Async jobs: heavy PDF indexing at scale → queue + worker  

FinSight MVP indexes in request; improvement = background worker.

## B5. Stateless API servers
Store session/state in DB/Redis — any instance can serve. Needed for horizontal scale (ties to DevOps bible).

## B6. 12-factor config
Config/secrets via environment — never hardcode keys (OpenAI/Pinecone).

---

# PART C — HTTP, REST, APIs

## C1. HTTP essentials
- **Method:** GET POST PUT PATCH DELETE  
- **Headers:** Content-Type, Authorization, Cache-Control, CORS  
- **Body:** JSON / multipart  
- **Status codes:** success / client error / server error  

## C2. Status code cheat (memorize)

| Code | Meaning | Use |
|------|---------|-----|
| 200 | OK | Successful GET/POST with body |
| 201 | Created | Resource created |
| 204 | No Content | Delete success often |
| 400 | Bad Request | Validation fail (bad PDF) |
| 401 | Unauthorized | Missing/invalid auth |
| 403 | Forbidden | Authenticated but not allowed |
| 404 | Not Found | Unknown document_id |
| 409 | Conflict | Duplicate / version conflict |
| 413 | Payload Too Large | File too big |
| 422 | Unprocessable | Semantic validation (common FastAPI) |
| 429 | Too Many Requests | Rate limit |
| 500 | Internal Error | Unexpected |
| 502 | Bad Gateway | Upstream (Pinecone/OpenAI) fail |
| 503 | Unavailable | Missing config / degraded |
| 504 | Timeout | Upstream slow |

**FinSight mapping:** PDF errors 400; vector/RAG failures 502; missing keys 503.

## C3. REST principles
- Resource-oriented URLs: `/users/1`, `/documents/{id}`  
- Use HTTP methods correctly  
- Stateless requests  
- Consistent JSON schemas  
- Don’t encode actions as `GET /doSomething` if it mutates  

## C4. Idempotency
- GET/PUT/DELETE ideally idempotent  
- POST create often isn’t — use idempotency keys for payments  

## C5. Pagination / filtering / sorting
`?limit=20&cursor=...` or `offset`  
Prefer cursor for large data.

## C6. Versioning
`/api/v1/...` or header versioning — plan before breaking clients.

## C7. OpenAPI / Swagger
FastAPI auto-generates `/docs` — great interview demo signal.

## C8. Multipart uploads
`multipart/form-data` for files. Backend uses memory/disk limits; validate type/size (PDF ≤ 25MB).

## C9. CORS (backend view)
Set `Access-Control-Allow-Origin` allowlist; handle OPTIONS preflight. Prefer same-origin proxy in prod.

## C10. API design for FinSight (example)

| Endpoint | Method | Job |
|----------|--------|-----|
| `/health` | GET | Liveness + config |
| `/upload` | POST | Ingest PDF |
| `/chat` | POST | Q&A |

Minimal surface → easier to secure later.

---

# PART D — NODE.JS + EXPRESS

## D1. What Node.js is
JavaScript **runtime** (V8) for servers — event-driven, non-blocking I/O. Great for API gateways, realtime, JSON APIs (Pramana).

## D2. Event loop (backend angle)
Node handles many concurrent connections with async I/O without one-thread-per-request. CPU-heavy work blocks the loop — offload (worker threads / separate service).

## D3. CommonJS vs ESM
`require` vs `import` — know both exist; modern = ESM.

## D4. Express mental model

```js
const app = express();
app.use(express.json());
app.use(cors({ origin: allowlist }));
app.get('/health', (req, res) => res.json({ ok: true }));
app.post('/leads', validate, async (req, res, next) => {
  try {
    const lead = await leadService.create(req.body);
    res.status(201).json(lead);
  } catch (e) { next(e); }
});
app.use(errorHandler);
```

## D5. Middleware pipeline
```
request → logging → auth → validate → route handler → response
                      ↘ error middleware
```

## D6. async errors
Wrap async routes or use wrapper — unhandled promise rejections can hang/crash.

## D7. Why Node for Pramana
JSON-heavy APIs, OpenAI HTTP calls, fast iteration with JS/TS fullstack shared types possible.

## D8. Next.js API routes as backend
Tata: `/api/predictions` reads JSON artifacts — BFF pattern (Backend-for-Frontend). Good for dashboards; heavy AI still better in dedicated FastAPI.

---

# PART E — PYTHON + FASTAPI (YOUR STRONGEST BACKEND STORY)

## E1. Why FastAPI
- Fast to write + high performance (Starlette/Pydantic)
- Native async
- Type hints → validation + OpenAPI
- Ideal for ML/AI backends

## E2. App structure (FinSight)

```
app/
  main.py          # app, CORS, exception handlers, lifespan
  config.py        # pydantic-settings from env
  routes/          # health, upload, chat
  services/        # pdf, embedding, pinecone, rag, container
  models/schemas   # request/response
  core/            # exceptions, configuration errors
```

**Interview line:** “Thin routes, fat services, typed schemas.”

## E3. Request lifecycle
```
HTTP → FastAPI routing → Pydantic validate
 → Depends() deps → service call → response model serialize
 → exception handlers map domain errors → status codes
```

## E4. Pydantic
Declares shapes; rejects bad input automatically (422).  
Response models keep contracts clear.

## E5. Dependency injection
`Depends(get_settings)` / service container — testable, swappable.

## E6. Lifespan / startup
Load settings, configure logging; **lazy-init** OpenAI/Pinecone so `/health` works even if keys missing (your Render fix).

## E7. Async vs sync in FastAPI
- `async def` for I/O-bound (HTTP to OpenAI)
- Sync heavy CPU (PDF parse) can block event loop — run in threadpool/`run_in_executor` at scale

## E8. CORS setup
Allow Vercel origins + regex for preview deploys.

## E9. Custom exceptions (memorize pattern)

| Exception | HTTP |
|-----------|------|
| PDFProcessingError | 400 |
| DocumentNotFoundError | 404 |
| VectorStoreError | 502 |
| RAGError | 502 |
| ConfigurationError | 503 |

## E10. Logging
Structured logs: time, level, module, message — debug Render from interviews.

## E11. Uvicorn
ASGI server runs FastAPI. Binds `HOST:PORT` (Render injects `PORT`).

## E12. Chat/upload service flows (speak aloud)

**Upload:** validate → extract → chunk → embed → upsert → return ids/counts  
**Chat:** embed query → retrieve top-K → prompt → GPT → citations  

(Details in FinSight guide — backend bible focuses on API engineering around it.)

---

# PART F — DATA MODELING & SQL / POSTGRESQL

## F1. Relational mental model
Tables = entities; rows = records; columns = fields; PK unique identity; FK relationships.

## F2. Normalization (interview level)
- **1NF:** atomic cells  
- **2NF:** no partial dependency on composite keys  
- **3NF:** no transitive dependency  

Denormalize carefully for read performance.

## F3. Keys & constraints
PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK — protect data integrity at DB layer (don’t trust clients).

## F4. SQL must-know

```sql
SELECT col FROM t WHERE ... ORDER BY ... LIMIT ...;
SELECT a.*, b.name FROM a JOIN b ON a.b_id = b.id;
LEFT JOIN  -- keep left rows even if no match
GROUP BY col HAVING COUNT(*) > 1;
INSERT INTO t (...) VALUES (...);
UPDATE t SET ... WHERE ...;
DELETE FROM t WHERE ...;
```

Aggregates: `COUNT SUM AVG MIN MAX`  
NULL: `IS NULL` not `= NULL`

## F5. Indexes
B-tree index speeds lookups/sorts/joins on columns — costs write overhead + space.  
Index FKs and frequent WHERE columns.  
**Explain:** without index on `email`, lookup may scan whole table.

## F6. Transactions & ACID
| Letter | Meaning |
|--------|---------|
| Atomicity | All or nothing |
| Consistency | Constraints held |
| Isolation | Concurrent transactions don’t stomp blindly |
| Durability | Committed data survives crash |

```sql
BEGIN;
-- updates
COMMIT; -- or ROLLBACK
```

## F7. Isolation anomalies (names)
Dirty read, non-repeatable read, phantom read — higher isolation → more safety, less concurrency.

## F8. N+1 query problem
1 query for parents + N queries for children in a loop. Fix: join, or batched `WHERE id IN (...)`.

## F9. Migrations
Versioned schema changes (Alembic/Prisma/Knex). Expand-contract for zero-downtime.

## F10. ORMs vs raw SQL
ORM faster to build; raw SQL for complex/perf. Know both exist. Supabase client is PostgREST-style API over Postgres.

## F11. PostgreSQL why
Reliable open-source RDBMS; JSONB; strong constraints; used under Supabase.

## F12. Supabase as backend data layer
Managed Postgres + Auth + RLS + Storage + auto APIs.  
**RLS (Row Level Security):** policies restrict which rows a role/user can see — critical multi-tenant pattern.

## F13. SQL vs NoSQL vs Vector
| Store | Best for |
|-------|----------|
| Postgres | Leads, users, billing, relations |
| Mongo/Document | Flexible documents (Oceara fullstack variants) |
| Redis | Cache, sessions, rate limits |
| S3 | Blobs |
| Pinecone | Embeddings similarity |

**FinSight:** vectors in Pinecone; no SQL for chunks required in MVP.  
**Pramana:** relational leads in Supabase/Postgres.

## F14. Example lead schema (Pramana-speakable)

```
leads(id, name, email, intent, score, status, source, created_at)
interactions(id, lead_id, role, message, created_at)
```

Routing rules write to correct tables after LLM extraction + validation.

## F15. Query planning mindset
`EXPLAIN ANALYZE` — see seq scan vs index scan when debugging slow SQL.

---

# PART G — AUTHENTICATION & SECURITY

## G1. AuthN vs AuthZ
- **Authentication:** who are you?  
- **Authorization:** what can you do?

## G2. Session vs JWT

| | Server sessions | JWT |
|--|-----------------|-----|
| State | Server stores session id | Token carries claims |
| Revoke | Easy | Harder until expiry/blocklist |
| Scale | Needs shared store | Easy with stateless APIs |

## G3. Password storage
Hash with **bcrypt/argon2** + salt. Never plaintext. Never reversible encryption for passwords.

## G4. JWT structure
`header.payload.signature` — verify signature; check `exp`; don’t trust payload without verify.

## G5. OAuth 2.0 / social login (light)
Delegate identity to Google etc.; receive tokens; map to local user.

## G6. API keys
For service-to-service (OpenAI). Rotate; restrict; never ship to browser.

## G7. Middleware auth pattern
```
Extract bearer token → verify → attach user to request → next
```

## G8. RBAC
Role-based access: `admin`, `viewer`, `owner` (Oceara landowner/admin/institution).

## G9. OWASP API top risks (name a few)
Broken auth, BOLA/IDOR (access others’ `document_id`), injection, excessive data exposure, rate limit lack, security misconfig, SSRF, unsafe consumption of third-party APIs.

**IDOR example:** `/chat` with someone else’s `document_id` — need auth + ownership checks for multi-tenant FinSight.

## G10. Input validation
Whitelist types/sizes; Pydantic/Zod; sanitize; parameterized SQL (never string-concat SQL).

## G11. SQL injection
`WHERE id = '" + user + "'"` — evil. Use bound parameters/ORM.

## G12. SSRF
Server fetches user-supplied URL — attacker hits internal metadata. Validate URLs/allowlists.

## G13. Rate limiting
Protect `/chat`/`/upload` from abuse/cost blowups (LLM $$). Token bucket / Redis counters.

## G14. HTTPS + secure headers
TLS in transit; HSTS; don’t leak stack traces to clients in prod.

## G15. Secrets
Env / Secrets Manager; rotate; least privilege IAM for AWS.

---

# PART H — CACHING, QUEUES, ASYNC

## H1. Why cache
Cut latency & DB/LLM cost for repeated reads.

## H2. Cache locations
| Layer | Example |
|-------|---------|
| Client/CDN | Static assets |
| API gateway | Rare |
| Redis | Session, hot queries |
| Application | In-memory LRU |
| DB | materialized views |

## H3. Cache strategies
- **Cache-aside:** read DB on miss; populate cache  
- **TTL:** expire automatically  
- **Invalidation:** hardest problem — on write delete/update key  

## H4. Redis use cases
Cache, rate limit, job queues, pub/sub, leaderboards.

## H5. Message queues
SQS / RabbitMQ / Redis lists — producers enqueue; workers process.  
Decouple upload indexing from HTTP response.

## H6. Idempotent consumers
Jobs may retry — make processing safe to run twice (upsert by key).

## H7. Retry + backoff
Transient OpenAI/Pinecone errors → exponential backoff + jitter; cap retries; don’t retry 400s blindly.

## H8. Timeout budgets
Set client timeouts; fail fast; return 504/502 mapped cleanly.

## H9. Webhooks
Third parties POST events to your endpoint — verify signatures; respond 200 quickly; process async.

## H10. Streaming responses (advanced FE+BE)
SSE/WebSockets for token streaming chat — FinSight improvement idea.

---

# PART I — RELIABILITY, OBSERVABILITY, TESTING

## I1. Defensive backend checklist
Validate → authorize → business rules → persist → map errors → log → metrics

## I2. Health endpoints
- Liveness: process up  
- Readiness: can serve (DB/keys)  
FinSight `/health` returns `configured` + `missing_env`.

## I3. Graceful degradation
Serve limited mode when Pinecone key missing rather than crash-loop (your Render lesson).

## I4. Structured logging fields
`request_id, user_id, route, latency_ms, status, error_code`

## I5. Metrics
QPS, error rate, p95 latency, queue depth, token spend.

## I6. Tracing
Follow one request across API → DB → OpenAI.

## I7. Testing pyramid backend
| Type | What |
|------|------|
| Unit | service functions |
| Integration | DB/API real-ish |
| Contract | schema compatibility |
| E2E | full flows |
| Load | k6/locust — find breaking point |

## I8. Test doubles
Mocks for OpenAI in CI — don’t call paid APIs in unit tests.

## I9. Migrations testing
Migrate up/down on CI against disposable DB.

## I10. Backward compatible APIs
Add fields optionally; don’t remove/rename without versioning.

---

# PART J — BACKEND SYSTEM DESIGN

## J1. Framework for answers
1. Requirements (functional + QPS + latency + consistency)  
2. API sketch  
3. Data model  
4. Happy path architecture  
5. Bottlenecks  
6. Scale plan (cache, replicas, queues)  
7. Security  
8. Observability  
9. Trade-offs  

## J2. Scale vocabulary
| Term | Meaning |
|------|---------|
| Vertical scale | Bigger machine |
| Horizontal scale | More machines + LB |
| Replication | Read replicas |
| Sharding | Split data by key |
| CQRS | Separate read/write models (advanced) |

## J3. Consistent hashing / sharding (light)
Partition users by `user_id % N` or hash rings — know existence for Magma screenshots.

## J4. CAP (practical)
Under partition, choose consistency vs availability. Most product APIs: strong consistency on writes for money/auth; eventual OK for feeds.

## J5. Design: URL shortener (classic)
API create/get; hash key; Postgres/Redis; redirect 302; analytics async; cache hot keys.

## J6. Design: Lead capture API (Pramana)
POST message → validate → LLM extract → schema validate → insert lead → enqueue notify → 201.  
Idempotency on client message id; rate limit per IP.

## J7. Design: Document Q&A API (FinSight)
Upload → store file S3 → enqueue ingest → worker chunk/embed → vector DB.  
Chat → retrieve → LLM → log → respond. Auth per user docs. Quotas on pages/tokens.

## J8. Design: Rate limiter
Token bucket in Redis: key=`user:id`, INCR/EXPIRE or Lua. Return 429 + Retry-After.

## J9. File processing at scale
Never do 200MB sync in web worker without timeout plan — async job + status endpoint `GET /documents/{id}/status`.

## J10. Fan-out integrations
Lead created → email + CRM + Slack — use queue so one failure doesn’t block others.

---

# PART K — YOUR PROJECTS AS BACKEND STORIES

## K1. FinSight backend pitch (60s)

> FastAPI backend with modular services. Upload validates PDFs, extracts text, chunks, embeds via OpenAI, upserts to Pinecone. Chat embeds the question, retrieves top-K chunks, builds a grounded prompt, returns GPT answers with citations. Pydantic validates I/O; custom exceptions map to HTTP; settings from env; lazy service init so health checks work on Render; CORS + Vercel proxy for the React client.

## K2. FinSight sequence — upload

```
POST /upload multipart
 → validate PDF/size
 → pdf_service.extract
 → chunk (1000/200)
 → embedding_service
 → pinecone_service.upsert(metadata)
 → 200 { document_id, page_count, chunk_count }
```

## K3. FinSight sequence — chat

```
POST /chat { question, document_id? }
 → embed question
 → similarity search top_k=5 (filter optional)
 → rag_service prompt (temp 0.1)
 → citations from metadata
 → 200 { answer, citations }
```

## K4. Pramana backend pitch

> Node APIs orchestrate multi-step LLM workflows: chat → structured extraction → validation → Postgres/Supabase routing → notifications. REST for realtime lead ops and third-party integrations; deployed on AWS EC2 with S3 for objects; CI/CD via GitHub Actions.

## K5. Tata “backend”

> Next.js API routes act as BFF over ML artifacts (`predictions.json`, alerts, metrics). Not a heavy Python serving layer in the demo — clear about that — while training lives in Python pipelines.

## K6. Oceara backend themes

> Role-based data access, REST resources for projects/MRV reports, audit trail; Supabase policies; optional chain registry writes for verification events.

## K7. Cross-cutting improvements (senior signal)

| Area | Next step |
|------|-----------|
| FinSight auth | JWT + per-user document ownership |
| FinSight ingest | Async queue + job status |
| Cost | Rate limits + caching frequent Qs |
| Observability | request_id tracing + OpenAI spend metrics |
| Pramana | Idempotent webhooks + retry queues |
| Multi-tenant | RLS / org_id everywhere |

---

# PART L — 150+ Q&A, CHEATS, 14-DAY PLAN

## L1. FOUNDATIONS

**Q1. What does a backend do?**  
A: Process requests, enforce rules, persist data, integrate services, return responses.

**Q2. Monolith vs microservices?**  
A: Single deployable vs distributed services — choose by scale/team, not hype.

**Q3. Stateless server?**  
A: No local session memory required; state in DB/Redis — enables horizontal scale.

**Q4. What is middleware?**  
A: Composable request/response pipeline (auth, logging, CORS).

**Q5. Sync vs async I/O?**  
A: Async frees thread/event loop while waiting on network/disk.

**Q6. CPU-bound vs I/O-bound?**  
A: CPU needs processes/workers; I/O benefits from async concurrency.

**Q7. What is an API contract?**  
A: Agreed request/response shapes + status semantics.

**Q8. Why validation on server?**  
A: Clients are untrusted; protects DB and logic.

**Q9. What is serialization?**  
A: Objects ↔ JSON/bytes for transport.

**Q10. Environment config why?**  
A: Same code, different secrets/endpoints per env.

---

## L2. HTTP / REST

**Q11. GET vs POST?**  
A: GET read/safe; POST create/action with body.

**Q12. PUT vs PATCH?**  
A: PUT replace; PATCH partial update.

**Q13. Idempotent method?**  
A: Multiple identical requests → same effect (GET/PUT/DELETE).

**Q14. When 401 vs 403?**  
A: 401 not authenticated; 403 authenticated but forbidden.

**Q15. When 400 vs 422?**  
A: Both client faults; 422 often semantic validation (FastAPI/Pydantic).

**Q16. When 502?**  
A: Gateway/proxy got invalid from upstream (OpenAI/Pinecone errors mapped).

**Q17. REST resource naming?**  
A: Nouns/plurals `/leads/123` not verbs `/getLead`.

**Q18. Pagination why?**  
A: Bound response size; protect DB/app.

**Q19. Cursor vs offset?**  
A: Cursor stable under inserts; offset simple but drifts.

**Q20. What is CORS?**  
A: Browser rule; server must allow origins for JS cross-site reads.

**Q21. Preflight OPTIONS?**  
A: Browser asks permission before non-simple cross-origin requests.

**Q22. Content-Type for JSON?**  
A: `application/json`.

**Q23. Multipart use?**  
A: File uploads with fields.

**Q24. Why not put secrets in URLs?**  
A: Logged in proxies/history; use headers/body.

**Q25. API versioning?**  
A: `/v1` to avoid breaking clients.

**Q26. HATEOAS?**  
A: Hypermedia links in responses — rarely required; know name.

**Q27. gRPC vs REST?**  
A: gRPC binary/protobuf efficient internal; REST ubiquitous public HTTP/JSON.

**Q28. GraphQL tradeoff?**  
A: Client shapes queries; complexity/caching/auth harder.

**Q29. WebSockets when?**  
A: Bidirectional realtime (chat presence); heavier than request/response.

**Q30. SSE?**  
A: Server→client event stream over HTTP — LLM token streaming.

---

## L3. NODE / EXPRESS

**Q31. What is Node?**  
A: JS runtime for servers built on V8 + libuv event loop.

**Q32. Why Node good for APIs?**  
A: Excellent concurrent I/O; JSON native; fullstack language share.

**Q33. What blocks the event loop?**  
A: Heavy CPU sync work, huge JSON parse, bcrypt without care (use async/libuv).

**Q34. Express middleware order matters?**  
A: Yes — executed in registration order.

**Q35. How handle async errors?**  
A: try/catch + `next(err)` or wrappers.

**Q36. What is body-parser / express.json?**  
A: Parses JSON body into `req.body`.

**Q37. Cluster mode idea?**  
A: Multiple Node processes for multi-core.

**Q38. Next API routes role?**  
A: Lightweight BFF endpoints colocated with frontend.

**Q39. Streams in Node?**  
A: Process large files without full memory load.

**Q40. require vs import?**  
A: CJS vs ESM module systems.

---

## L4. FASTAPI / PYTHON

**Q41. Why FastAPI?**  
A: Typed, validated, async, auto OpenAPI, fast DX for AI APIs.

**Q42. What is ASGI?**  
A: Async server gateway interface — Uvicorn speaks it.

**Q43. Pydantic purpose?**  
A: Data validation/parsing using Python types.

**Q44. Depends()?**  
A: Dependency injection for settings/DB/auth.

**Q45. Response model why?**  
A: Filter/serialize outputs; document schema.

**Q46. BackgroundTasks?**  
A: Fire lightweight post-response work (not full queue).

**Q47. Lifespan events?**  
A: Startup/shutdown hooks for pools/clients.

**Q48. Why lazy init services?**  
A: Avoid crash on missing keys; health still serves.

**Q49. Sync route in async app risk?**  
A: Blocks event loop under load.

**Q50. How map domain errors?**  
A: Exception handlers → consistent JSON + status.

**Q51. Upload file type in FastAPI?**  
A: `UploadFile` + size/content checks.

**Q52. What is Uvicorn worker count?**  
A: Multiple processes for concurrency/CPU.

**Q53. pydantic-settings?**  
A: Load typed config from env/.env.

**Q54. OpenAPI benefit?**  
A: Live docs + client generation + contract.

**Q55. GIL meaning for backend?**  
A: One Python bytecode thread at a time — use processes for CPU parallel.

---

## L5. DATABASES / SQL

**Q56. What is a primary key?**  
A: Unique row identifier.

**Q57. Foreign key?**  
A: Reference enforcing relational integrity.

**Q58. What is an index?**  
A: Structure speeding lookups at write cost.

**Q59. When index doesn’t help?**  
A: Low selectivity / functions on column / tiny tables.

**Q60. INNER vs LEFT JOIN?**  
A: Inner matching only; left keeps all left rows.

**Q61. GROUP BY purpose?**  
A: Aggregate per group.

**Q62. HAVING vs WHERE?**  
A: HAVING filters after aggregation.

**Q63. Transaction?**  
A: Atomic unit of work — commit/rollback.

**Q64. ACID?**  
A: Atomicity Consistency Isolation Durability.

**Q65. What is N+1?**  
A: Loop queries per parent row — fix with join/batch.

**Q66. Migration?**  
A: Versioned schema change.

**Q67. SQL injection fix?**  
A: Parameterized queries / ORM binds.

**Q68. EXPLAIN ANALYZE?**  
A: Shows real query plan + timings.

**Q69. Postgres JSONB?**  
A: Indexable JSON documents in relational DB.

**Q70. Soft delete?**  
A: `deleted_at` flag instead of physical delete.

**Q71. Connection pool why?**  
A: Reuse DB connections — handshake is expensive.

**Q72. Read replica?**  
A: Scale reads; eventual lag possible.

**Q73. Unique constraint vs app check?**  
A: DB constraint is source of truth under concurrency.

**Q74. Supabase RLS?**  
A: Row policies enforce per-user access in Postgres.

**Q75. SQL vs Pinecone?**  
A: Relational facts vs semantic vector similarity.

---

## L6. AUTH / SECURITY

**Q76. AuthN vs AuthZ?**  
A: Identity vs permissions.

**Q77. Why hash passwords?**  
A: Breach doesn’t reveal plaintext; use bcrypt/argon2.

**Q78. JWT benefit/drawback?**  
A: Stateless scale / harder revoke.

**Q79. Where store JWT on web?**  
A: Prefer memory or httpOnly secure cookie — not localStorage if XSS risk high.

**Q80. Refresh tokens?**  
A: Short access + longer refresh rotation pattern.

**Q81. IDOR?**  
A: Access resource by changing id — check ownership.

**Q82. Rate limit why?**  
A: Abuse, DoS, LLM cost control.

**Q83. Least privilege?**  
A: Minimal rights for keys/roles/IAM.

**Q84. SSRF?**  
A: Server tricked into requesting internal URLs.

**Q85. CORS is not auth?**  
A: Correct — browsers only; not a security boundary for non-browser clients.

**Q86. Encrypt vs hash?**  
A: Encrypt reversible with key; hash one-way.

**Q87. Secrets in git?**  
A: Never — rotate if leaked.

**Q88. HTTPS why?**  
A: Confidentiality + integrity in transit.

**Q89. RBAC?**  
A: Permissions by role.

**Q90. API key vs user JWT?**  
A: Machine/service vs end-user identity.

---

## L7. CACHE / QUEUE / SCALE

**Q91. Cache-aside?**  
A: App reads cache; on miss load DB and fill.

**Q92. Invalidation hard why?**  
A: Stale vs thundering herds vs complexity.

**Q93. Redis use cases?**  
A: Cache, sessions, rate limits, queues.

**Q94. TTL?**  
A: Auto-expire keys.

**Q95. Why message queue?**  
A: Decouple producers/consumers; buffer spikes; retries.

**Q96. At-least-once delivery?**  
A: May duplicate — need idempotency.

**Q97. Exponential backoff?**  
A: Wait 1s,2s,4s… + jitter on retries.

**Q98. Horizontal scaling APIs?**  
A: More instances behind LB; shared state externalized.

**Q99. Bottleneck examples?**  
A: DB CPU, lock contention, LLM latency, single EC2.

**Q100. Circuit breaker?**  
A: Stop calling failing dependency temporarily.

**Q101. Bulkhead?**  
A: Isolate resources so one fault doesn’t sink all.

**Q102. Timeout budget?**  
A: Total time allocated across downstream calls.

**Q103. Fan-out?**  
A: One event triggers many downstream actions.

**Q104. Backpressure?**  
A: Slow consumers signal producers to slow down.

**Q105. CDN vs Redis?**  
A: Edge static/content vs app-level data cache.

---

## L8. OBSERVABILITY / TESTING / QUALITY

**Q106. Structured logging?**  
A: JSON fields for search/correlation.

**Q107. request_id why?**  
A: Trace one call across logs/services.

**Q108. p95 latency?**  
A: 95% of requests faster than this — tail-aware.

**Q109. Health vs ready?**  
A: Process alive vs safe to receive traffic.

**Q110. Unit vs integration test?**  
A: Isolated functions vs real dependencies.

**Q111. Contract test?**  
A: Consumer/provider schema agreement.

**Q112. Mock OpenAI in CI why?**  
A: Cost, speed, determinism.

**Q113. Graceful shutdown?**  
A: Stop new traffic; finish in-flight; close pools on SIGTERM.

**Q114. Backward compatible change?**  
A: Additive optional fields safe.

**Q115. Feature flag on backend?**  
A: Toggle behavior without redeploying clients.

---

## L9. SYSTEM DESIGN / SCENARIOS

**Q116. Design lead API.**  
A: Validate→extract→persist→enqueue notify; auth; rate limit; idempotency key.

**Q117. Design file upload.**  
A: Pre-signed S3; metadata DB; async virus scan; status API.

**Q118. Design rate limiter.**  
A: Redis token bucket per user/IP; 429 + Retry-After.

**Q119. ChatGPT-like backend cost control.**  
A: Quotas, smaller models, cache, max tokens, abuse detection.

**Q120. Multi-tenant documents.**  
A: `org_id/user_id` on rows + RLS/authz checks on every read.

**Q121. How handle OpenAI outage?**  
A: Timeouts, retries, circuit breaker, degraded message, queue later.

**Q122. DB down strategy?**  
A: Health fail ready; serve cached reads if safe; don’t accept writes blindly.

**Q123. Exactly-once myth?**  
A: Hard in distributed systems — prefer idempotent at-least-once.

**Q124. Pick FastAPI vs Express for AI?**  
A: FastAPI stronger Python AI ecosystem; Express fine for orchestration/JSON apps.

**Q125. When add Redis to FinSight?**  
A: Cache identical questions; rate limit; session if auth added.

---

## L10. PROJECT-SPECIFIC

**Q126. Why modular services in FinSight?**  
A: Testability; swap Pinecone/OpenAI; keep routes thin.

**Q127. Why 502 on VectorStoreError?**  
A: Upstream dependency failure, not client fault.

**Q128. Why 503 on missing keys?**  
A: Service misconfigured/unavailable — not a bad user request.

**Q129. Why temperature 0.1?**  
A: More deterministic factual answers.

**Q130. Why not return raw LLM only?**  
A: Citations + grounding required for trust.

**Q131. Pramana validation after LLM?**  
A: LLMs hallucinate fields — schema/business rules gate DB writes.

**Q132. Why Postgres for leads?**  
A: Relational queries, constraints, reporting, integrity.

**Q133. Tata API routes backend?**  
A: BFF over ML JSON artifacts for dashboard — clarify vs full model server.

**Q134. How secure upload today vs next?**  
A: Type/size now; auth, malware scan, per-user isolation next.

**Q135. Cold start backend UX?**  
A: Health wake + frontend banner; don’t pretend 50ms if free tier sleeps.

---

## L11. MORE RAPID (136–160)

**Q136. What is BFF?** Backend-for-frontend tailored API.  
**Q137. What is ORM?** Object-relational mapper.  
**Q138. What is connection leak?** Unclosed DB conns exhausting pool.  
**Q139. What is optimistic locking?** Version field prevents lost updates.  
**Q140. What is pessimistic locking?** `SELECT FOR UPDATE`.  
**Q141. What is CQRS?** Split read/write models.  
**Q142. What is event sourcing?** Store events as source of truth.  
**Q143. What is saga?** Distributed transaction via steps/compensations.  
**Q144. What is 2PC?** Two-phase commit — heavy.  
**Q145. What is base URL versioning downside?** URL churn.  
**Q146. What is mTLS?** Mutual TLS service identity.  
**Q147. What is service mesh?** Sidecar traffic policy (Istio) — name-level.  
**Q148. What is backoffice admin auth?** Separate hardened role + audit.  
**Q149. What is PII?** Personal data — minimize logs.  
**Q150. What is data retention?** Delete/anonymize policies.  
**Q151. What is upsert?** Insert or update on conflict.  
**Q152. What is UNIQUE(email)?** Enforces one account per email.  
**Q153. What is cascade delete risk?** Accidental mass deletion.  
**Q154. What is seed data?** Initial rows for envs.  
**Q155. What is fixture?** Test data setup.  
**Q156. What is smoke test?** Tiny post-deploy health checks.  
**Q157. What is canary API deploy?** Small % traffic new version.  
**Q158. What is schema registry?** For evolving event schemas.  
**Q159. What is dead letter queue?** Poison messages quarantine.  
**Q160. Your 20s backend pitch?** “I ship typed REST backends in FastAPI/Node with solid validation, Postgres, and production error/health patterns — FinSight RAG API and Pramana lead APIs.”

---

## L12. CHEAT SHEETS

### Request pipeline
```
Auth → Validate → Authorize → Service → DB/3rd party → Map errors → Log → Respond
```

### Status quick pick
```
400 bad input | 401 auth | 403 forbid | 404 missing
409 conflict | 429 rate | 500 bug | 502 upstream | 503 unavailable
```

### SQL join reminder
```
INNER = matches only
LEFT  = all left + matches
```

### FastAPI map
```
Route → Service → Client(OpenAI/Pinecone/DB)
Exceptions → HTTP
Settings → env
```

### Scale levers
```
Cache → queue → more instances → read replicas → shard (last)
```

---

## L13. WHITEBOARDS

### Generic API
```
Client → LB → API → Redis
                  → Postgres
                  → Worker ← Queue
```

### FinSight
```
React → FastAPI → OpenAI
                → Pinecone
```

### Pramana lead
```
Chat UI → Node API → OpenAI extract → validate → Supabase → notify
```

---

## L14. 14-DAY BACKEND STUDY PLAN

| Day | Focus | Exit check |
|-----|-------|------------|
| 1 | HTTP/REST/status/CORS | Design 5 endpoints with codes |
| 2 | Architecture layers + 12-factor | Draw FinSight folders |
| 3 | Node/Express middleware | Write mental error middleware |
| 4 | FastAPI + Pydantic + deps | Explain upload validation path |
| 5 | SQL joins/indexes/transactions | Write lead+interactions queries |
| 6 | N+1, EXPLAIN, migrations | Fix an N+1 aloud |
| 7 | Auth JWT/sessions/RBAC/IDOR | Secure document_id access design |
| 8 | Security OWASP API | 10 threats + mitigations |
| 9 | Redis cache + rate limit | Design 429 limiter |
| 10 | Queues + retries + idempotency | Async ingest design |
| 11 | Observability + health/ready | Incident: OpenAI 500s |
| 12 | System design drills | Lead API + Doc Q&A timed |
| 13 | 160 Q&A rapid fire | Redo misses |
| 14 | Full mock | FinSight+Pramana backend deep dive |

**Daily:** 10 status-code flashcards + redraw one architecture + 1 SQL snippet.

---

## L15. FINAL MINDSET

Backend interviews reward engineers who:
1. Validate untrusted input  
2. Choose correct status codes  
3. Keep routes thin and logic testable  
4. Know SQL indexes/transactions  
5. Design for failure (timeouts, retries, degradation)  
6. Know when to add cache/queue — and when not to  

Tie every concept to:
- **FinSight** FastAPI modular AI API  
- **Pramana** Node + Postgres lead automation  
- **Tata** BFF API routes  
- **Oceara** roles + audit + REST  

*— End of Backend Interview Bible —*  
*If you can teach this file, Magma-level backend rounds won’t scare you.*
