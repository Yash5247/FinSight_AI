# YASH MATHUR — CS FUNDAMENTALS + SYSTEM DESIGN BIBLE
### OS · OOP · DBMS · CN · System Design — Magma / FAANG / SDE Full Bar

**Goal:** One file for core CS theory + full system design interview prep.  
Study until you can teach every section and draw architectures on a whiteboard without freezing.

**Companions:** Master · ML · DevOps · Frontend · Backend · FinSight guides.

**How this maps to you:**
| Topic | Tie-in |
|-------|--------|
| OS (process, concurrency) | EC2 processes, Node event loop, Docker, Uvicorn workers |
| OOP | NPTEL Elite UML/Java; clean service classes in FastAPI/Node |
| CN | HTTPS, DNS, CORS, LB, REST over TCP |
| DBMS | Postgres/Supabase, indexes, transactions (Backend bible deeper SQL) |
| System Design | FinSight RAG API, Pramana lead platform, upload→S3, rate limits |

---

# TABLE OF CONTENTS

**PART A** — Interview Game Plan  
**PART B** — Operating Systems  
**PART C** — OOP + Design Principles  
**PART D** — DBMS Essentials (CS theory)  
**PART E** — Computer Networks  
**PART F** — System Design Foundations  
**PART G** — Building Blocks Deep Dive  
**PART H** — Classic System Design Questions (full walkthroughs)  
**PART I** — 180+ Q&A Rapid Fire  
**PART J** — Cheat Sheets + Whiteboards + 21-Day Plan  

---

# PART A — INTERVIEW GAME PLAN

## A1. What these rounds test

| Round | Focus | Win |
|-------|-------|-----|
| OS | Process/thread, memory, scheduling, deadlock | Precise definitions + example |
| OOP | Pillars, SOLID, UML thinking | Design a class model aloud |
| CN | TCP/HTTP/DNS/TLS | Trace a URL end-to-end |
| System Design | Ambiguity → architecture | Clarify, estimate, trade-offs |

## A2. System design answer skeleton (ALWAYS)

1. **Clarify** functional + non-functional (QPS, latency, consistency, storage)  
2. **Estimates** (users, QPS, storage, bandwidth) — Fermi style  
3. **API** sketch  
4. **High-level diagram**  
5. **Data model**  
6. **Deep dives** (bottleneck components)  
7. **Scale & failure**  
8. **Trade-offs / next iterations**  

## A3. One-liner positioning

> “I know CS fundamentals deeply enough to reason about production systems I’ve shipped — APIs, databases, cloud, and AI backends — and I design by requirements and trade-offs, not buzzwords.”

---

# PART B — OPERATING SYSTEMS

## B1. What an OS does
Resource manager + abstraction layer: CPU, memory, disk, devices; provides processes, files, networking APIs.

## B2. Process vs Thread (CRITICAL)

| | Process | Thread |
|--|---------|--------|
| Address space | Own | Shared within process |
| Isolation | Strong | Weaker |
| Creation cost | Higher | Lower |
| Crash impact | Usually contained | Can take process down |
| Communication | IPC | Shared memory + sync |

**Examples:** Chrome multi-process; Node one process + event loop (+ worker threads); Uvicorn multiple worker processes.

## B3. Process states
`New → Ready → Running → Waiting/Blocked → Terminated` (+ Ready↔Waiting)

## B4. Context switch
Save/restore CPU state when scheduler switches tasks. Too many → thrash overhead.

## B5. Scheduling (know names + idea)
| Algo | Idea |
|------|------|
| FCFS | First come |
| SJF | Shortest job |
| Round Robin | Time slices (quantum) |
| Priority | Higher priority first (starvation risk) |
| Multilevel feedback | Interactive vs batch balance |

**Metrics:** throughput, turnaround, waiting, response time.

## B6. Concurrency vs parallelism
- Concurrency: interleaved progress (many tasks in progress)  
- Parallelism: simultaneous execution on multiple cores  

## B7. Race conditions
Outcome depends on timing. Fix with locks/atomics/immutable designs.

## B8. Mutex, Semaphore, Monitor
- **Mutex:** mutual exclusion lock (one owner)  
- **Semaphore:** counter for signaling/resources  
- **Monitor:** language-level sync with condition variables  

## B9. Deadlock — Coffman conditions (ALL required)
1. Mutual exclusion  
2. Hold and wait  
3. No preemption  
4. Circular wait  

**Handle:** prevention, avoidance (Banker’s), detection+recovery, ostrich (ignore if rare).

## B10. Memory hierarchy
Registers → Cache (L1/L2/L3) → RAM → SSD → HDD → Network storage  
Closer = faster + smaller + costlier.

## B11. Virtual memory
Each process sees virtual address space; OS maps to physical via page tables.  
**Page fault:** needed page not in RAM → load from disk (slow).

## B12. Paging vs Segmentation
- Paging: fixed-size pages; avoids external fragmentation  
- Segmentation: variable logical segments (code/data/stack)  

## B13. Thrashing
Too much paging; CPU busy swapping; throughput collapses. Fix: reduce multiprogramming / add RAM.

## B14. Caching locality
- Temporal: reuse soon  
- Spatial: nearby addresses  

## B15. I/O & filesystems (light)
Blocking vs non-blocking I/O; inode concept; permissions (ties Linux DevOps).

## B16. Kernel vs user mode
Privileged instructions only in kernel; syscalls transition safely.

## B17. Syscall examples
`read, write, open, fork, exec, mmap, socket`

## B18. Interrupts & exceptions
Hardware signals / software faults that divert CPU to handler.

## B19. Producer-consumer / bounded buffer
Classic sync problem — semaphore/mutex patterns.

## B20. OS → your stack mapping
| Concept | Practice |
|---------|----------|
| Process | EC2 app / Docker container / uvicorn workers |
| Thread/async | Node event loop, FastAPI async I/O |
| Virtual memory | Why big PDF processing needs care |
| Isolation | Containers vs VMs |

---

# PART C — OOP + DESIGN PRINCIPLES

## C1. Object-Oriented Programming
Model software as **objects** bundling **state (data)** + **behavior (methods)**.

## C2. Four pillars (MEMORIZE + EXAMPLE EACH)

### Encapsulation
Hide internals; expose controlled interface.  
`private fields + getters` / service methods not dumping DB rows.

### Abstraction
Show essential, hide complexity.  
`PaymentProcessor.charge()` hides Stripe details.

### Inheritance
Is-a reuse: `Dog extends Animal`. Prefer carefully — deep hierarchies hurt.

### Polymorphism
Same interface, different behavior.  
`shape.area()` for Circle/Rect; interface `Storage.save()` → S3 or local.

## C3. Class vs Object
Class = blueprint; Object = instance.

## C4. Constructor / destructor
Init / cleanup resources.

## C5. Method overloading vs overriding
- Overloading: same name, different params (compile-time poly; Java)  
- Overriding: subclass redefines parent method (runtime poly)  

## C6. Abstract class vs Interface
| Abstract class | Interface |
|----------------|-----------|
| Can have state + partial impl | Contract (language-dependent defaults) |
| Single inheritance (Java) | Multiple interfaces |

## C7. Composition over inheritance
“Has-a” often safer than “is-a” deep trees.  
`Car has Engine` > `Car extends Engine`.

## C8. SOLID (CRITICAL for Magma)

| Letter | Principle | One line |
|--------|-----------|----------|
| **S** | Single Responsibility | One reason to change |
| **O** | Open/Closed | Open to extension, closed to modification |
| **L** | Liskov Substitution | Subtypes must be usable as parents |
| **I** | Interface Segregation | No fat interfaces clients don’t need |
| **D** | Dependency Inversion | Depend on abstractions; inject deps |

**FinSight example:** routes depend on `PineconeService` abstraction; S = pdf vs rag services separated.

## C9. DRY / KISS / YAGNI
Don’t Repeat Yourself; Keep It Simple; You Aren’t Gonna Need It.

## C10. Coupling & Cohesion
Want **low coupling**, **high cohesion**.

## C11. UML (your NPTEL)
- Class diagram: classes, fields, methods, relationships  
- Sequence diagram: time-ordered message flows  
- Use case: actors ↔ system  

**Interview:** draw class boxes for Lead, Interaction, LeadService.

## C12. Design patterns (know these 10)

| Pattern | Idea | Example |
|---------|------|---------|
| Singleton | One instance | Settings/config (careful in tests) |
| Factory | Create without exposing class | `createStorage(type)` |
| Strategy | Swap algorithms | Ranker / embedding provider |
| Observer | Pub/sub events | Notify on lead created |
| Adapter | Wrap incompatible API | Third-party CRM adapter |
| Decorator | Add behavior dynamically | Auth middleware wrapping handler |
| Facade | Simple front to subsystem | `RAGService` facade over embed+search+LLM |
| Proxy | Control access | API gateway / lazy init |
| Command | Encapsulate action | Job queue tasks |
| Repository | Data access abstraction | `LeadRepository` |

## C13. Anti-patterns
God class, spaghetti, premature abstraction, golden hammer.

## C14. OOP in Python/JS honesty
Python/JS are multi-paradigm; you still apply OOP for structure (classes/modules/services).

---

# PART D — DBMS ESSENTIALS (CS THEORY)

*(SQL drills also in Backend bible — here = theory for CS interviews)*

## D1. DBMS vs File system
DBMS: query language, integrity, concurrency, recovery, security.

## D2. Schema & instance
Schema = structure; instance = data at a moment.

## D3. Keys
Superkey, candidate key, primary key, foreign key, composite key.

## D4. Normalization goals
Reduce redundancy & update anomalies. 1NF→2NF→3NF→BCNF (know definitions).

## D5. ER model
Entities, attributes, relationships (1:1, 1:N, M:N), cardinality.

## D6. Joins conceptually
Combine relations by predicates.

## D7. Indexing
B+ trees common for range; hash for equality. Trade write cost.

## D8. Transactions ACID
As in Backend bible — must be fluent.

## D9. Concurrency control
Locks (shared/exclusive), MVCC (Postgres), isolation levels.

## D10. Recovery
WAL / logs → redo/undo after crash.

## D11. CAP for distributed DB
Consistency, Availability, Partition tolerance — pick 2 under partition.

## D12. SQL vs NoSQL decision
Structured relations/joins/strong constraints → SQL.  
Flexible docs/horizontal simple key access → NoSQL sometimes.

---

# PART E — COMPUTER NETWORKS

## E1. Layer models

### OSI (7) — name them
1 Physical · 2 Data Link · 3 Network · 4 Transport · 5 Session · 6 Presentation · 7 Application

### TCP/IP (practical 4)
Link → Internet (IP) → Transport (TCP/UDP) → Application (HTTP/DNS…)

**Interview:** Map HTTP → App; TCP → Transport; IP → Network.

## E2. What happens when you type https://pramana15.com

```
1. Browser cache / OS DNS → resolve name to IP (DNS)
2. TCP 3-way handshake to :443
3. TLS handshake (certs, keys)
4. HTTP request (GET /)
5. Server response (HTML/JSON)
6. Browser parse/render; may open more connections for assets
```

Practice saying this in <60s.

## E3. IP addressing
IPv4 `a.b.c.d`; private ranges `10/8`, `172.16/12`, `192.168/16`.  
Public vs private; NAT maps private→public.

## E4. Subnet / CIDR (light)
`10.0.0.0/24` → 256 addresses (approx usable 254). VPC/subnets use this.

## E5. DNS
Hierarchical: recursive resolver → root → TLD → authoritative.  
Records: **A/AAAA** (IP), **CNAME**, **MX**, **TXT**, **NS**.  
TTL caches answers.

## E6. TCP vs UDP

| | TCP | UDP |
|--|-----|-----|
| Connection | Yes | No |
| Reliable | Yes (ACK/retransmit) | Best effort |
| Ordered | Yes | No |
| Speed | More overhead | Lower latency |
| Use | HTTP, SSH, DB | DNS, video, gaming |

## E7. TCP 3-way handshake
`SYN → SYN-ACK → ACK` then data.  
Teardown: FIN/ACK sequence.

## E8. Flow control vs congestion control
- Flow: sender↔receiver window (don’t overwhelm receiver)  
- Congestion: don’t overwhelm network (AIMD idea)

## E9. HTTP versions
- HTTP/1.1: persistent connections, text headers  
- HTTP/2: multiplexing, binary framing, HPACK  
- HTTP/3: QUIC over UDP  

## E10. HTTPS / TLS
Encrypts application data; cert proves server identity (CA chain).  
TLS 1.2/1.3 handshakes establish keys.

## E11. HTTP methods & status
Covered in Backend bible — still list GET/POST/PUT/PATCH/DELETE + 2xx/4xx/5xx fluency.

## E12. Cookies, sessions, tokens
Cookie = browser-stored; can be httpOnly/Secure/SameSite. Sessions server-side; JWT often Authorization header.

## E13. CORS
Browser same-origin policy; cross-origin XHR needs server allow headers. Not a substitute for auth.

## E14. Load balancing
Distribute connections/requests across instances. L4 (TCP) vs L7 (HTTP path/host). Health checks.

## E15. Proxy types
- Forward proxy: client-side  
- Reverse proxy: Nginx/ALB in front of servers  
- CDN: geographically distributed caches  

## E16. Firewall / Security Groups
Allow/deny by port + IP. Stateful SG in AWS.

## E17. Ports to know
22 SSH · 53 DNS · 80 HTTP · 443 HTTPS · 5432 Postgres · 6379 Redis

## E18. Latency vs bandwidth
Latency = delay; bandwidth = throughput capacity.  
Optimize APIs for both (fewer RTTs, compression, caching, CDN).

## E19. Packet loss / retransmission
TCP recovers; manifests as higher latency. UDP apps must handle themselves.

## E20. WebSockets
Upgrade from HTTP; full-duplex persistent — chats/live dashboards.

## E21. Idempotency & retries on networks
Networks fail — clients retry; servers must tolerate duplicates.

## E22. CN → your projects
DNS+TLS to Vercel/EC2; REST JSON; LB mental model; CORS proxy FinSight; S3 over HTTPS.

---

# PART F — SYSTEM DESIGN FOUNDATIONS

## F1. Functional vs Non-functional requirements

| Functional | Non-functional (ilities) |
|------------|---------------------------|
| Features users do | Latency, availability, consistency, cost, security, scalability |

Always ask NFRs explicitly.

## F2. Back-of-envelope estimation

```
DAU × actions/day / 86400 ≈ average QPS
Peak QPS ≈ 2–5× average (or given)
Storage = users × objects × size × retention
Bandwidth = QPS × response size
```

Show units. Round to orders of magnitude.

## F3. Availability math
```
99%     ≈ 3.65 days down/year
99.9%   ≈ 8.7 hours
99.99%  ≈ 52 minutes
```
Redundancy + failover + health checks.

## F4. Latency numbers every engineer should know (orders)

```
L1 cache         ~1 ns
RAM              ~100 ns
SSD random       ~100 µs
HDD              ~10 ms
Same AZ network  ~0.5 ms
Cross-region     ~30–150 ms
```
Design to avoid disk/cross-region on hot path when possible.

## F5. Scalability
Ability to handle growth by adding resources.  
Vertical vs horizontal — prefer horizontal for web tiers.

## F6. Reliability vs availability
Reliable = correct results; available = up and responding. Related but not identical.

## F7. Consistency models
- Strong: reads see latest write  
- Eventual: same if no new writes, after some time  
- Read-your-writes / causal (mention if advanced)  

## F8. CAP theorem
On network partition, choose Consistency or Availability (P always needed in distributed).  
Examples: banking leans C; social feed often A/eventual.

## F9. PACELC (bonus)
If Partition → A/C tradeoff; Else → Latency vs Consistency tradeoff.

## F10. Single point of failure (SPOF)
One component whose death takes system down — eliminate with redundancy.

## F11. Load & capacity planning
Design for peak; autoscale with cooldown; shed load (rate limit) before melt.

## F12. SLI / SLO / SLA
Indicator / Objective / Agreement — from SRE.

## F13. Design principles
- Keep it simple first  
- Separate read/write paths if needed  
- Async for slow work  
- Cache hot data  
- Idempotent writes  
- Secure by default  
- Observable  

---

# PART G — SYSTEM DESIGN BUILDING BLOCKS

## G1. Client → DNS → CDN → LB → App → Cache → DB → Services

Draw this skeleton every time, then customize.

## G2. Application servers
Stateless web/API tier. Autoscale. Rolling deploys.

## G3. Databases
- Primary for writes  
- Replicas for reads  
- Sharding when single primary insufficient  
- Choose SQL/NoSQL by access patterns  

## G4. Caching layers
Browser → CDN → Redis/Memcached → app → DB  
**Cache stampede:** many miss together — lock/singleflight/sim soft TTL.

## G5. Message queues
Buffer, decouple, retry. At-least-once + idempotency.

## G6. Object storage (S3)
Blobs; not transactional DB. Pre-signed URLs.

## G7. Search
Inverted index (Elasticsearch) for text; vector DB for semantic.

## G8. Rate limiting algorithms
Token bucket, leaky bucket, fixed/sliding window — Redis common.

## G9. API Gateway
Auth, routing, rate limit, TLS termination — single entry.

## G10. Auth service
Central identity; JWTs/sessions; OAuth.

## G11. Blob + metadata pattern
S3 object + Postgres row with key/owner/status — uploads everywhere.

## G12. Fan-out
- **Write fan-out:** push to many feeds on write (FB classic)  
- **Read fan-out:** pull/aggregate on read  
Trade CPU/storage vs read latency.

## G13. Consistent hashing
Distribute keys across nodes with minimal remapping when nodes add/remove.

## G14. Leader election / consensus (light)
Raft/Paxos — know “replicas agree on leader/log” for Magma name-drop.

## G15. Bloom filters (light)
Probabilistic set membership — “maybe yes / definitely no”; cache/DB optimization.

## G16. CDN caching rules
Cache static forever with hashed filenames; careful with personalized HTML.

## G17. Multi-region
Active-active hard (conflict resolution); active-passive simpler DR.

## G18. Observability stack
Logs, metrics, traces, alerts on golden signals.

## G19. Security building blocks
WAF, TLS, secrets manager, least privilege IAM, private subnets, encryption at rest.

## G20. Cost as a requirement
Cheaper architecture that meets SLOs often wins — serverless vs always-on tradeoffs.

---

# PART H — CLASSIC SYSTEM DESIGN WALKTHROUGHS

For each: Requirements → Estimate → API → Design → Deep dive → Scale → Failures.

---

## H1. URL Shortener (bit.ly)

**Functional:** create short URL; redirect; optional expiry/custom; analytics.  
**NFR:** low latency redirect; high availability; huge read:write.

**Estimate:** 100M new URL/month → ~40 QPS write; redirects 100× → ~4k QPS read.

**API:**
- `POST /urls {longUrl}` → `{shortCode}`
- `GET /{code}` → 302 Location longUrl

**Design:**
```
Client → LB → API
              → Redis (code→url hot)
              → DB (code, long, user, created)
```

**Short code:** base62 of counter / hash+collision retry / Snowflake id encoded.  
**Redirect path:** cache-first.  
**Analytics:** async queue → analytics DB.

**Trade-offs:** hash collision handling; hot keys; custom aliases uniqueness.

---

## H2. Pastebin / File share light

Upload text/file → id → retrieve.  
S3 for content > DB for metadata; TTL lifecycle; rate limit; virus scan async.

---

## H3. Rate Limiter (service)

**Req:** limit N req / user / window; return 429.

**Algos:**
- Fixed window (cheap, burst at edges)
- Sliding window log/counter
- Token bucket (smooth + burst)

**Design:** API Gateway / middleware → Redis INCR+EXPIRE or Lua.  
Headers: `X-RateLimit-Remaining`, `Retry-After`.  
Distributed: Redis cluster; sticky not required.

---

## H4. News Feed (Twitter/X light)

**Functional:** post tweet; follow; home timeline.  
**NFR:** read-heavy; low latency feed.

**Models:** User, Tweet, Follow(follower, followee).

**Fan-out on write:** on tweet, push id to followers’ cache lists (costly for celebrities).  
**Fan-out on read:** fetch followees’ recent tweets merge-sort (costly CPU).  
**Hybrid:** regular users write fan-out; celebrities read fan-out.

**Cache:** Redis timelines; CDN for media; search via ES.

---

## H5. Chat / Messaging (WhatsApp light)

**Req:** 1:1 and group messages; online status; delivery receipts.

**Design:**
```
Client ↔ WS Gateway ↔ Chat Service ↔ Message Store
                              ↔ Presence (Redis)
                              ↔ Push notifications
```

**Ordering:** per-conversation sequence numbers.  
**Delivery:** at-least-once + client dedupe.  
**Media:** S3 pre-signed.  
**Groups:** fan-out to members via queue.

---

## H6. Instagram / Photo sharing light

Upload → S3; metadata DB; feed; follow graph; CDN images; async thumbnail worker; rate limit; hot celebrity hybrid feed.

---

## H7. YouTube / Video streaming light

Upload → object storage; transcode pipeline (many resolutions); CDN progressive/HLS; metadata DB; views counter async; recommendations separate.

**Key:** never serve large video from app server disk.

---

## H8. Uber / Location matching light

Drivers send geo updates (high QPS) → Redis geo / quadtree.  
Riders request → find nearest drivers → match service → trip state machine.  
Consistent trip store; websocket updates.

---

## H9. E-commerce product + checkout light

Catalog DB + search ES; cart Redis; inventory service with strong consistency; order service + payment + idempotency keys; outbox/queue for emails.

---

## H10. Notification system

Events → Notification service → templates → channels (email/SMS/push/webhook) via providers; prefer queue; user prefs; retries; DLQ; rate limit per channel.

---

## H11. Search autocomplete

Trie / ES edge n-grams; cache top queries; personalize lightly; debounce client; regional indexes.

---

## H12. Web crawler

Frontier queue of URLs; politeness delay per domain; fetchers; parser; dedupe URL store; respect robots.txt; scale with distributed frontier.

---

## H13. Distributed cache

Consistent hashing; replication; eviction LRU; cache aside vs write-through; thundering herd protection.

---

## H14. Ticket booking (movie)

Seat inventory with strong consistency; hold with TTL; payment; prevent double book via transactions/conditional updates; waitlist queue.

---

## H15. FinSight-scale Document Q&A (YOUR design)

**Req:** upload PDF; ask questions; citations; multi-user.

**NFR:** ingest may be slow OK async; chat p95 few seconds; cost control; no cross-tenant leak.

**API:**
- `POST /documents` upload → `{id, status}`
- `GET /documents/{id}` status
- `POST /chat` `{document_id, question}` → answer+citations

**Design:**
```
Client → API Gateway (auth, rate limit)
      → App servers (FastAPI)
      → S3 (PDF)
      → Queue → Ingest workers (parse/chunk/embed)
      → Vector DB (Pinecone)
      → Postgres (docs metadata, ownership)
      → OpenAI (embed + chat)
      → Redis (rate limit, optional Q cache)
```

**Security:** ownership checks on `document_id` (IDOR).  
**Scale:** more workers; cache identical questions; smaller models for easy queries.  
**Failures:** OpenAI outage → 502/503 + retry; partial index status.

**This is your strongest original design — practice 20 minutes timed.**

---

## H16. Pramana Lead Automation Platform (YOUR design)

```
Chat UI → API → LLM extract → Validate → Postgres
                              → Queue → Notify email/CRM
Auth · Rate limit · Idempotency on message_id · Audit log
```

Metrics: conversion, latency to first response, extraction accuracy.

---

## H17. Metrics to propose in every design
QPS, p99 latency, error rate, lag (queues), cache hit ratio, cost per 1k requests.

---

## H18. How to deepen mid-interview
Interviewer: “Dig into X.”  
You: redraw X only — data schema, failure mode, API, consistency choice.

---

## H19. Common trade-off phrases (use naturally)
- “I’d start simple SQL; shard only when metrics force it.”  
- “Writes are strongly consistent; feed reads eventually consistent.”  
- “Async this path so user request stays under 200ms.”  
- “Celebrity / hot-key problem needs a special case.”  

---

## H20. Red flags to avoid
- Jumping to Kafka+K8s+Druid for a todo app  
- Ignoring auth  
- No estimation  
- No failure modes  
- Saying “just use blockchain” for MRV without problem fit (Oceara: use for auditability, not hype)

---

# PART I — 180+ Q&A RAPID FIRE

## I1. OPERATING SYSTEMS

**Q1. Process vs thread?**  
A: Process = own address space; threads share process memory; cheaper context, less isolation.

**Q2. What is context switch?**  
A: Saving/restoring CPU state to run another task.

**Q3. Concurrency vs parallelism?**  
A: Many tasks in progress vs simultaneous multi-core execution.

**Q4. Race condition?**  
A: Bug from unsynchronized shared-state access order.

**Q5. Deadlock four conditions?**  
A: Mutual exclusion, hold-and-wait, no preemption, circular wait.

**Q6. How prevent deadlock?**  
A: Break a Coffman condition (e.g., resource ordering).

**Q7. Mutex vs semaphore?**  
A: Mutex ownership lock; semaphore signaling/counting.

**Q8. Virtual memory?**  
A: Abstraction mapping virtual addresses to physical via pages.

**Q9. Page fault?**  
A: Page not in RAM — OS fetches from disk.

**Q10. Thrashing?**  
A: Excessive paging destroying throughput.

**Q11. What is scheduling?**  
A: Choosing next ready process/thread for CPU.

**Q12. Round robin?**  
A: Equal time quantum rotation — fair interactive.

**Q13. User vs kernel mode?**  
A: Restricted vs privileged execution; syscalls bridge.

**Q14. What is a syscall?**  
A: Controlled request for OS services.

**Q15. Multiprogramming?**  
A: Multiple programs loaded to improve CPU utilization.

**Q16. Critical section?**  
A: Code accessing shared resource needing exclusion.

**Q17. Producer-consumer?**  
A: Shared buffer sync problem.

**Q18. Memory hierarchy why?**  
A: Balance speed/cost/size with locality.

**Q19. Fragmentation internal vs external?**  
A: Wasted inside allocation vs wasted between blocks.

**Q20. Copy-on-write?**  
A: Share pages until a write; then copy — fork optimization.

**Q21. Zombie process?**  
A: Finished but not reaped by parent (PCB remains).

**Q22. Orphan process?**  
A: Parent died; often adopted by init.

**Q23. DMA?**  
A: Device transfers memory without continuous CPU.

**Q24. Interrupt?**  
A: Signal diverting CPU to handler.

**Q25. Spooling?**  
A: Queue I/O jobs (classic printer example).

---

## I2. OOP / DESIGN

**Q26. Four OOP pillars?**  
A: Encapsulation, Abstraction, Inheritance, Polymorphism.

**Q27. Encapsulation example?**  
A: Private balance; deposit/withdraw methods enforce rules.

**Q28. Polymorphism example?**  
A: `notify()` email/SMS implementations via interface.

**Q29. Overloading vs overriding?**  
A: Same name different signature vs redefine parent method.

**Q30. Abstract class vs interface?**  
A: Partial impl+state vs pure contract (language nuances).

**Q31. Composition vs inheritance?**  
A: Has-a often safer/flexible than deep is-a.

**Q32. SOLID S?**  
A: Single Responsibility — one reason to change.

**Q33. SOLID O?**  
A: Open for extension, closed for modification.

**Q34. SOLID L?**  
A: Subtypes substitutable without breaking callers.

**Q35. SOLID I?**  
A: Many specific interfaces > one fat interface.

**Q36. SOLID D?**  
A: Depend on abstractions; inject implementations.

**Q37. High cohesion?**  
A: Module elements closely related.

**Q38. Low coupling?**  
A: Modules minimally dependent.

**Q39. Singleton risk?**  
A: Hidden global state; testing pain.

**Q40. Factory why?**  
A: Decouple creation from use.

**Q41. Strategy pattern?**  
A: Interchangeable algorithms behind interface.

**Q42. Observer pattern?**  
A: Publishers notify subscribers of events.

**Q43. Adapter pattern?**  
A: Translate incompatible interfaces.

**Q44. Facade?**  
A: Simplified API over complex subsystem — RAGService.

**Q45. Repository pattern?**  
A: Abstract persistence behind collection-like interface.

**Q46. DRY?**  
A: Don’t Repeat Yourself — careful not to over-abstract.

**Q47. YAGNI?**  
A: Don’t build unused speculative features.

**Q48. God class anti-pattern?**  
A: One class does everything.

**Q49. UML class diagram shows?**  
A: Classes, attributes, methods, relationships.

**Q50. Sequence diagram shows?**  
A: Time-ordered interactions between objects/actors.

---

## I3. DBMS

**Q51. What is DBMS?**  
A: Software managing structured data with query/integrity/concurrency/recovery.

**Q52. Primary vs foreign key?**  
A: Unique identity vs reference to another table’s key.

**Q53. 1NF?**  
A: Atomic attributes; no repeating groups.

**Q54. 2NF?**  
A: 1NF + no partial dependency on part of composite key.

**Q55. 3NF?**  
A: 2NF + no transitive dependency of non-key on non-key.

**Q56. ACID?**  
A: Atomicity, Consistency, Isolation, Durability.

**Q57. Why index?**  
A: Speed read/lookup/join at write & space cost.

**Q58. What is transaction?**  
A: All-or-nothing unit of work.

**Q59. Dirty read?**  
A: Reading uncommitted data of another txn.

**Q60. MVCC idea?**  
A: Readers see snapshots; writers don’t block readers as much (Postgres).

**Q61. CAP?**  
A: Under partition, trade Consistency vs Availability.

**Q62. SQL vs NoSQL?**  
A: Choose by access patterns, consistency, joins, team skill.

**Q63. Normalization tradeoff?**  
A: Integrity vs join-heavy read cost — selective denormalize.

**Q64. B+ tree why common?**  
A: Balanced; great range scans; DB indexes.

**Q65. WAL?**  
A: Write-ahead log for durability/recovery.

---

## I4. COMPUTER NETWORKS

**Q66. OSI 7 layers?**  
A: Phys, DataLink, Network, Transport, Session, Presentation, Application.

**Q67. TCP vs UDP?**  
A: Reliable ordered connection vs lightweight unreliable datagrams.

**Q68. TCP handshake?**  
A: SYN, SYN-ACK, ACK.

**Q69. What is DNS?**  
A: Resolves names to IPs (and other records).

**Q70. What is TLS?**  
A: Encrypts & authenticates connection for HTTPS.

**Q71. What happens on URL enter?**  
A: DNS→TCP→TLS→HTTP→render (plus assets).

**Q72. HTTP/2 benefit?**  
A: Multiplexed streams over one connection.

**Q73. IP private ranges why?**  
A: Local addressing + NAT to conserve public IPv4.

**Q74. NAT?**  
A: Map many private hosts through public IP(s).

**Q75. Reverse proxy?**  
A: Sits in front of servers; TLS, routing, buffering.

**Q76. CDN?**  
A: Edge caches closer to users.

**Q77. Load balancer L4 vs L7?**  
A: TCP/UDP vs HTTP-aware routing.

**Q78. CORS purpose?**  
A: Controlled browser cross-origin reads.

**Q79. Cookie Secure + HttpOnly?**  
A: HTTPS only; not readable by JS.

**Q80. WebSocket vs HTTP?**  
A: Persistent bidirectional vs request/response.

**Q81. Port 443?**  
A: HTTPS.

**Q82. Latency vs bandwidth?**  
A: Delay vs capacity.

**Q83. Packet loss effect on TCP?**  
A: Retransmits → higher latency, lower goodput.

**Q84. Idempotent retries why needed?**  
A: Networks duplicate/timeout.

**Q85. Same-origin policy?**  
A: Browser isolates origins by scheme/host/port.

**Q86. DNS TTL?**  
A: How long resolvers cache a record.

**Q87. Anycast idea?**  
A: Same IP advertised from many places — route to nearest.

**Q88. QUIC/HTTP3?**  
A: UDP-based transport reducing head-of-line blocking.

**Q89. Firewall vs SG?**  
A: Network filtering; SG = cloud instance-level stateful FW.

**Q90. mTLS?**  
A: Both client & server present certificates.

---

## I5. SYSTEM DESIGN FOUNDATIONS

**Q91. First step in design interview?**  
A: Clarify functional + non-functional requirements.

**Q92. How estimate QPS?**  
A: Users × actions/day / 86400; peak multiplier.

**Q93. Vertical vs horizontal scale?**  
A: Bigger machine vs more machines.

**Q94. Stateless app tier why?**  
A: Easy load-balance & replace instances.

**Q95. SPOF?**  
A: Component whose failure takes system down.

**Q96. Availability 99.9% downtime/year?**  
A: ~8.7 hours.

**Q97. Strong vs eventual consistency?**  
A: Immediate latest vs converges later.

**Q98. Cache-aside?**  
A: Read cache; on miss load DB and populate.

**Q99. Why message queue?**  
A: Decouple, buffer spikes, retries, async.

**Q100. At-least-once + idempotency?**  
A: Duplicates possible; make handlers safe.

**Q101. Fan-out on write vs read?**  
A: Push at write time vs aggregate at read time.

**Q102. Consistent hashing why?**  
A: Minimal key remaps when nodes change.

**Q103. Object storage use?**  
A: Large blobs — images, PDFs, videos.

**Q104. When shard a DB?**  
A: Single primary can’t handle data/QPS — after other levers.

**Q105. Rate limiting purpose?**  
A: Protect system & fair usage / cost.

**Q106. Token bucket?**  
A: Tokens refill; request spends token; allows controlled bursts.

**Q107. CDN for dynamic HTML?**  
A: Careful — personalization & cache keys matter.

**Q108. Multi-region hardest part?**  
A: Data consistency & conflict resolution.

**Q109. Backpressure?**  
A: Slow consumers force producers to slow/drop.

**Q110. Circuit breaker?**  
A: Trip open on failures; avoid cascading outages.

**Q111. SLI/SLO/SLA?**  
A: Measure / target / contractual promise.

**Q112. Golden signals?**  
A: Latency, traffic, errors, saturation.

**Q113. Bloom filter?**  
A: Probabilistic membership; false positives possible.

**Q114. Leader election why?**  
A: Single writer/coordinator among replicas.

**Q115. Design smell?**  
A: Over-engineering early; ignoring auth/estimates.

---

## I6. CLASSIC DESIGNS SHORT ANSWERS

**Q116. URL shortener redirect path?**  
A: LB→API/cache→302 to long URL; DB authoritative.

**Q117. Short code generation?**  
A: Base62 counter / hash+retry / distributed ID.

**Q118. News feed celebrity problem?**  
A: Hybrid fan-out; don’t push to millions sync.

**Q119. Chat ordering?**  
A: Per-conversation sequence / Lamport-ish ids.

**Q120. Video processing?**  
A: Upload S3 → transcoder workers → CDN variants.

**Q121. Uber matching?**  
A: Geo index nearest drivers + trip state machine.

**Q122. Booking double-seat prevention?**  
A: Transactional conditional update / locks / version.

**Q123. Autocomplete backend?**  
A: Trie/ES prefixes + cache popular queries.

**Q124. Notification fanout?**  
A: Queue per channel; prefs; retries; DLQ.

**Q125. Search vs DB LIKE?**  
A: Inverted index systems scale text search better.

**Q126. How design FinSight multi-tenant?**  
A: Auth + ownership on docs; filter vector metadata; RLS/org_id.

**Q127. How async FinSight ingest?**  
A: Return job id; worker embeds; client polls status.

**Q128. Where Redis in Pramana?**  
A: Rate limit, session, hot lead caches, queues.

**Q129. Analytics pipeline?**  
A: App events → queue → warehouse → dashboards (async).

**Q130. Payment idempotency?**  
A: Idempotency-Key header; store result of first success.

---

## I7. MIXED / SCENARIO

**Q131. API slow suddenly — OS angle?**  
A: CPU steal, thrashing, FD limits, thread pool exhaustion.

**Q132. API slow — CN angle?**  
A: DNS, TLS, packet loss, cross-region, LB misconfig.

**Q133. Data inconsistency after deploy?**  
A: Cache invalidation, replica lag, bug, dual writes.

**Q134. How OOP helps large backend?**  
A: Clear service boundaries, testable interfaces, SOLID.

**Q135. Why TCP for HTTP?**  
A: Reliability/ordering for request/response correctness.

**Q136. When UDP?**  
A: Latency-sensitive media; app handles loss.

**Q137. Docker vs VM OS isolation?**  
A: Shared kernel namespaces vs guest OS — DevOps overlap.

**Q138. GC pause as OS/runtime issue?**  
A: Runtime stop-the-world affecting latency tails.

**Q139. How CAP applies to feed?**  
A: Prefer availability + eventual consistency often.

**Q140. How CAP applies to payments?**  
A: Prefer consistency.

**Q141. Design review checklist?**  
A: Reqs, estimates, API, data, scale, fail, sec, obs, cost.

**Q142. Bottleneck finding method?**  
A: Measure; don’t guess — metrics/traces first.

**Q143. Hot key problem?**  
A: One key absorbs traffic — local cache, split, replica.

**Q144. Thundering herd?**  
A: Many clients stampede miss — lock/singleflight.

**Q145. Zero downtime need from CS?**  
A: LB drain, health, rolling, compatible schemas.

**Q146. Exactly-once end-to-end?**  
A: Extremely hard; usually idempotent at-least-once.

**Q147. Why indexes slow writes?**  
A: Extra structures updated per insert.

**Q148. Connection pool exhaustion?**  
A: Leaks/slow queries → new reqs wait/fail.

**Q149. Head-of-line blocking?**  
A: One slow message blocks others (HTTP/1.1); mitigated HTTP/2/3.

**Q150. Your 30s system design pitch?**  
A: “Clarify SLOs → estimate → simple modular design → deepen bottleneck → fail/scale/secure.”

---

## I8. MORE RAPID (151–185)

**Q151. PCB?** Process control block — OS metadata for process.  
**Q152. IPC?** Inter-process communication (pipes, sockets, queues, shm).  
**Q153. Nice value?** Unix priority hint.  
**Q154. Swap space?** Disk area backing virtual memory.  
**Q155. NUMA?** Non-uniform memory access on multi-socket.  
**Q156. Green threads?** User-level threads multiplexed.  
**Q157. Async IO model?** Overlap waits without blocking thread.  
**Q158. Encapsulation breaks when?** Public mutable fields leak invariants.  
**Q159. LSP violation example?** Square extending Rectangle with broken setWidth.  
**Q160. DI benefit?** Testability + swappable implementations.  
**Q161. ER cardinality M:N?** Needs join/bridge table.  
**Q162. Surrogate key?** Synthetic PK (UUID/serial) not business meaning.  
**Q163. Natural key?** From domain (email) — careful mutability.  
**Q164. Covering index?** Index satisfies query without table lookup.  
**Q165. ARP?** Map IP→MAC on LAN.  
**Q166. DHCP?** Dynamic host network config.  
**Q167. ICMP?** Ping/traceroute diagnostics.  
**Q168. SYN flood?** Half-open TCP exhaustion attack.  
**Q169. Slowloris?** Hold many HTTP connections open.  
**Q170. DDoS mitigation?** Rate limit, anycast, WAF, scrubbing, autoscaling+shedding.  
**Q171. Blue/green?** Two envs; switch traffic.  
**Q172. Canary?** Gradual % rollout.  
**Q173. Feature flag?** Decouple deploy from release.  
**Q174. Outbox pattern?** Write event with DB txn; publisher drains — reliable messaging.  
**Q175. Saga?** Distributed txn via steps + compensations.  
**Q176. CQRS?** Separate read/write models.  
**Q177. Event sourcing?** Store state as events.  
**Q178. Two-phase commit?** Coordinated commit — blocking/fragile at scale.  
**Q179. Quorum read/write?** R+W>N for consistency in replicas.  
**Q180. Hinted handoff?** Temporary store for down replica (Dynamo-style).  
**Q181. Vector clock?** Capture concurrent version causality.  
**Q182. Merkle tree?** Detect divergence efficiently (sync/replication).  
**Q183. Consistent hashing virtual nodes?** Better load balance.  
**Q184. Read repair?** Fix stale replicas on read path.  
**Q185. Your CS+design closer?** “I connect OS/CN/DB theory to systems I’ve shipped — FinSight, Pramana — and design with estimates and failure modes.”

---

# PART J — CHEATS, WHITEBOARDS, 21-DAY PLAN

## J1. OS CHEAT
```
Process ≠ Thread
Deadlock = ME + Hold&Wait + NoPreempt + Circular
Virtual memory + page fault + thrashing
Sync: mutex / semaphore / avoid races
```

## J2. OOP CHEAT
```
Pillars: Encapsulate · Abstract · Inherit · Polymorph
SOLID: S O L I D
Prefer composition; DI; small interfaces
Patterns: Factory Strategy Observer Adapter Facade Repository
```

## J3. CN CHEAT
```
URL: DNS → TCP → TLS → HTTP
TCP reliable; UDP fast
LB · Reverse proxy · CDN · Firewall
HTTPS = HTTP + TLS
```

## J4. DESIGN CHEAT
```
Clarify → Estimate → API → Diagram → Data → Deep → Fail/Scale/Sec
Cache → Queue → Replica → Shard (in that order of levers)
CAP under partition; pick C or A intentionally
```

## J5. WHITEBOARDS TO PRACTICE DAILY

### OS
```
Ready Queue → CPU → Blocked (I/O) → Ready
```

### URL enter
```
Browser → DNS → TCP/TLS → Edge/CDN → LB → App → DB
```

### Generic web system
```
Client → CDN → LB → App ×N → Redis
                         ↘ Primary DB → Replicas
                         ↘ Queue → Workers
                         ↘ S3
```

### FinSight
```
Client → API → S3 + Queue → Workers → Vector DB
           ↘ Postgres meta
           ↘ OpenAI
```

### OOP Lead domain
```
LeadService → LeadRepository → Postgres
     ↓
NotificationPublisher → Queue
```

---

## J6. 21-DAY STUDY PLAN

| Day | Focus | Exit test |
|-----|-------|-----------|
| 1–2 | OS process/thread/sync/deadlock | Explain deadlock + fix |
| 3 | OS memory/paging/thrashing | Page fault story |
| 4–5 | OOP pillars + SOLID + UML | Design Lead class model |
| 6 | Design patterns ×10 | Name use for each in your apps |
| 7 | DBMS keys/normalization/ACID | Normalize a bad schema |
| 8–9 | CN layers/TCP/DNS/TLS/HTTP | 60s “type URL” speech |
| 10 | CN LB/CDN/proxy/security | Draw VPC+LB+app+DB |
| 11 | Design foundations+estimates | Estimate QPS/storage for FinSight |
| 12 | Building blocks cache/queue/shard | When each lever |
| 13 | URL shortener + rate limiter | Timed 35 min each |
| 14 | Feed + chat | Timed 45 min |
| 15 | Video/Uber/booking light | One timed |
| 16 | FinSight full design | Timed 45 min — your ace |
| 17 | Pramana platform design | Timed 35 min |
| 18 | 100 OS/OOP/CN Qs | Redo misses |
| 19 | 85 design Qs | Redo misses |
| 20 | Mixed mock | OS+CN rapid + 1 design |
| 21 | Full mock | Intro + FinSight design + CAP/TCP/SOLID |

**Daily habit:** 1 whiteboard + 15 Qs + 1 trade-off paragraph aloud.

---

## J7. FINAL MINDSET

CS fundamentals are the **language** of system design.  
System design is **applied CS** under product constraints.

You crack Magma-level rounds when you can:
1. Define OS/OOP/CN terms cleanly  
2. Trace a request across network + runtime  
3. Estimate before drawing boxes  
4. Choose consistency/caching/queues with reasons  
5. Map designs to FinSight & Pramana authenticity  

*— End of CS Fundamentals + System Design Bible —*  
*If you can teach this file, Magma CS + design rounds won’t scare you.*
