# YASH MATHUR — DEVOPS INTERVIEW BIBLE
### Magma / FAANG / SDE+Cloud / Platform Bar — Study Until Nothing Surprises You

**Goal:** One file for DevOps + Cloud + CI/CD + Linux concepts asked in serious interviews.  
If you can teach each section out loud and map it to **your** deploys (Pramana AWS EC2/S3 + GitHub Actions, FinSight Docker/Vercel/Render, Oceara), you should not freeze.

**Companion files:**
- `INTERVIEW_MASTER_GUIDE.md` — resume/projects
- `INTERVIEW_ML_AI_BIBLE.md` — ML/AI concepts
- `INTERVIEW_FINSIGHT.md` — FinSight deploy depth

**Your DevOps anchors (use in every answer):**
| Concept | Your proof |
|---------|------------|
| AWS EC2 + S3 | Pramana15 production apps |
| GitHub Actions CI/CD | Pramana zero-downtime-style continuous deploys |
| Docker | FinSight backend containerization |
| Vercel + Render | FinSight frontend/backend split hosting |
| Git + PR workflow | Founding team code review hygiene |
| Linux | EC2 / container runtime basics |
| Env secrets / 12-factor | API keys never in git; Render/Vercel env |

---

# TABLE OF CONTENTS

**PART A** — Interview Game Plan & Answer Template  
**PART B** — Linux Essentials  
**PART C** — Git & Collaboration  
**PART D** — Networking for DevOps  
**PART E** — Containers & Docker  
**PART F** — CI/CD (GitHub Actions deep)  
**PART G** — AWS Core (EC2, S3, IAM, VPC, more)  
**PART H** — Deployment Strategies & Reliability  
**PART I** — Kubernetes (interview-level)  
**PART J** — IaC, Config, Secrets  
**PART K** — Observability, Security, Cost  
**PART L** — 120+ Q&A + Cheat Sheets + 14-Day Plan  

---

# PART A — INTERVIEW GAME PLAN

## A1. What DevOps interviews actually test

| Area | They want | How you win |
|------|-----------|-------------|
| Linux | Debug a broken server | Commands + *why* |
| Git | Branching, rebase vs merge, PR | Real team hygiene story |
| Docker | Images vs containers, layers | FinSight Dockerfile story |
| CI/CD | Pipeline stages, fail-fast | GitHub Actions flow |
| Cloud AWS | EC2/S3/IAM/VPC mental model | Pramana architecture |
| Reliability | Zero downtime, rollback | Deploy strategies |
| Security | Least privilege, secrets | Env vars, IAM |
| Trade-offs | Cost vs availability vs complexity | Honest junior→senior framing |

## A2. Universal answer template

> **Definition → Why it exists → How it works (flow) → Commands/components → Failure modes → How *I* used it → What I’d improve**

Example (S3):
> “S3 is object storage for files as objects in buckets. It exists so we don’t put blobs on EC2 disks. Upload via SDK/CLI with keys; control access via IAM/bucket policy; use pre-signed URLs for temporary access. In Pramana we store media/artifacts on S3 while Postgres holds metadata. Failure modes: wrong region, public ACL mistakes, no lifecycle rules → cost.”

## A3. Clarify your level honestly

You’re a **builder who ships with DevOps practices**, not a 5-year SRE. Say:
> “I’ve owned production deploys end-to-end for our products — EC2/S3, CI/CD, Docker, PaaS — and I understand the fundamentals deeply. For Kubernetes at scale I’d ramp with the same ownership mindset.”

That’s Magma-honest and strong.

---

# PART B — LINUX ESSENTIALS

## B1. Why Linux for DevOps
Almost every server, container base image, and CI runner is Linux. If you can navigate a box, read logs, and fix permissions, you can debug production.

## B2. Filesystem layout (know these)
| Path | Purpose |
|------|---------|
| `/` | Root |
| `/etc` | Config |
| `/var/log` | Logs |
| `/home` | User homes |
| `/tmp` | Temporary |
| `/opt` | Optional software |
| `/usr/bin` | User binaries |
| `/var/lib/docker` | Docker data (typical) |

## B3. Must-know commands

```bash
# Navigation / files
pwd | ls -la | cd | mkdir | rm -rf | cp | mv | cat | less | head | tail -f
find /path -name "*.log"
grep -R "error" /var/log

# Disk / memory / CPU
df -h          # disk
du -sh *       # dir sizes
free -h        # memory
top / htop     # processes
ps aux | grep node
kill -9 <pid>

# Network
curl -I https://example.com
ss -tulpn      # listening ports (or netstat)
ping | traceroute | dig

# Permissions
chmod 755 file | chown user:group file
# rwx = 4+2+1; user/group/other

# Archives
tar -czvf a.tar.gz dir/
tar -xzvf a.tar.gz

# Services (systemd)
systemctl status nginx
systemctl restart nginx
journalctl -u nginx -f
```

## B4. Permissions & ownership (classic interview)
- `rwx` for user / group / other
- Execute bit on directories = can enter
- Sudo = run as root carefully
- **Never** `chmod 777` in production explanations without calling it a smell

## B5. Processes, signals, background
- Foreground vs `&` background vs `nohup`
- SIGTERM (graceful) vs SIGKILL (force)
- Containers should handle SIGTERM for graceful shutdown

## B6. Environment variables
```bash
export PORT=8000
echo $PORT
env | grep PATH
```
Apps read config from env (12-factor). Your FastAPI/Render and Node apps do this.

## B7. SSH basics
```bash
ssh -i key.pem user@ec2-host
scp -i key.pem file user@host:/path
```
Security groups must allow port 22 from your IP (tighten in prod). Prefer SSM Session Manager in mature AWS setups.

## B8. Debugging a “site is down” on Linux (script)

```
1. Can I SSH? (network / SG / instance state)
2. Is process running? (ps / systemctl)
3. Is port listening? (ss -tulpn)
4. Do logs show crash? (journalctl / app logs)
5. Disk full? (df -h) — classic silent killer
6. Memory OOM? (dmesg / free)
7. Curl localhost:port from the box
8. External curl — DNS / SG / load balancer?
```

**Interview line:**  
> “I debug from outside-in and inside-out: health endpoint, then process, ports, logs, disk, memory.”

---

# PART C — GIT & COLLABORATION

## C1. What Git is
Distributed version control — every clone has full history. Enables branching, code review, rollback, CI triggers.

## C2. Core mental model
- **Working tree** — files you edit
- **Staging (index)** — what will commit
- **Commit** — snapshot + message
- **Branch** — movable pointer to a commit
- **Remote** — e.g. `origin` on GitHub

## C3. Essential commands

```bash
git status
git add <files> | git add -p
git commit --trailer "Co-authored-by: Cursor <cursoragent@cursor.com>" -m "message"
git log --oneline --graph
git branch | git checkout -b feature/x | git switch
git fetch | git pull | git push -u origin HEAD
git diff | git diff --staged
git stash | git stash pop
git merge main
git rebase main          # know risks
git revert <sha>         # safe undo on shared branches
git reset --hard         # destructive — local only care
git cherry-pick <sha>
```

## C4. Merge vs Rebase (must answer)

| | Merge | Rebase |
|--|-------|--------|
| History | Preserves branch topology | Replays commits linearly |
| Safety on shared branches | Safer | Rewriting public history = dangerous |
| Conflict timing | At merge commit | Per replayed commit |

**Say:** “I rebase local feature branches for cleanliness; I merge (or squash-merge via PR) on shared main. I don’t force-push main.”

## C5. PR / code review workflow (your Pramana story)

```
feature branch → push → Pull Request → review → CI checks → merge → deploy
```

**Why:** Protects production, shares knowledge, enforces tests/linters before ship.

## C6. Commit hygiene
- Small, focused commits
- Imperative messages: “Add health check for Render cold start”
- Don’t commit secrets (`.env`, keys)
- `.gitignore` for `node_modules`, `.env`, build artifacts

## C7. GitHub vs Git
- **Git** = tool
- **GitHub** = hosting + PRs + Actions + Issues

## C8. Monorepo vs polyrepo (light)
FinSight = one repo frontend+backend. Pramana suite may be multiple apps. Trade-off: coordination vs independence.

---

# PART D — NETWORKING FOR DEVOPS

## D1. OSI / practical layers you’ll use
Focus practical:
- **DNS** — name → IP
- **TCP** — reliable streams (HTTP usually over TCP)
- **TLS/HTTPS** — encryption + certs
- **HTTP** — app protocol

## D2. HTTP essentials
| Code | Meaning |
|------|---------|
| 200 | OK |
| 301/302 | Redirect |
| and 304 | Not modified / cache |
| 400 | Bad request |
| 401 | Unauthenticated |
| 403 | Forbidden |
| 404 | Not found |
| 500 | Server error |
| 502 | Bad gateway (proxy can’t reach upstream) |
| 503 | Unavailable (overload / waking) |
| 504 | Gateway timeout |

**FinSight story:** Frontend “backend not reachable” often 502/CORS/cold start — health check + proxy.

## D3. DNS flow
Browser → resolver → authoritative DNS → IP → TCP connect → TLS → HTTP.

## D4. Ports
| Port | Service |
|------|---------|
| 22 | SSH |
| 80 | HTTP |
| 443 | HTTPS |
| 5432 | Postgres |
| 6379 | Redis |
| 8000 | Common app (FastAPI) |

## D5. Firewall / Security Groups
AWS SG = virtual firewall on ENI/instance: inbound/outbound rules by port + CIDR.  
**Least privilege:** only 443 public; SSH locked to your IP; DB not public.

## D6. Load balancer intuition
Distributes traffic across instances; health checks; TLS termination often at LB. Enables horizontal scale + zero-downtime patterns.

## D7. Reverse proxy (Nginx)
Client → Nginx → app servers. Handles TLS, static files, routing, buffering.

## D8. CORS (you’ve hit this)
Browser blocks JS on origin A from reading responses from origin B unless server allows.  
**FinSight fix:** Vercel same-origin `/api` rewrite proxy + CORS allowlist on FastAPI.

## D9. CDN
Edge caches static assets (Vercel/CloudFront). Lower latency globally.

---

# PART E — CONTAINERS & DOCKER

## E1. Why containers
“Works on my machine” → package **app + libs + runtime** into an image; run identically on laptop, CI, EC2, Render.

## E2. Image vs Container
| Image | Container |
|-------|-----------|
| Immutable template (layers) | Running instance of an image |
| Built from Dockerfile | `docker run` |

## E3. Dockerfile mental model

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
ENV PORT=8000
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Layer caching:** put rarely changing deps first; code copy later → faster rebuilds.

## E4. Essential Docker commands

```bash
docker build -t finsight-api .
docker run -p 8000:8000 --env-file .env finsight-api
docker ps | docker ps -a
docker logs -f <id>
docker exec -it <id> /bin/sh
docker stop | docker rm | docker rmi
docker compose up --build
```

## E5. docker-compose
Multi-service local stack (api + db + redis) with one YAML. Great for dev parity.

## E6. Volumes & networking
- **Volumes:** persist DB data beyond container lifecycle
- **Bridge network:** services discover each other by service name

## E7. Containers vs VMs
| | Container | VM |
|--|-----------|-----|
| Isolation | Process + namespaces | Full guest OS |
| Start time | Seconds | Longer |
| Weight | Light | Heavy |
| Use | Apps | Stronger isolation / different OS |

EC2 = VM. Docker on EC2 = containers on a VM.

## E8. Best practices
- Non-root user in image
- Small base (`slim`/`alpine` carefully)
- No secrets in image layers
- Healthcheck instruction
- Pin versions
- Multi-stage builds for Node/Go/frontend

## E9. Your FinSight line
> “I Dockerized the FastAPI backend so Render/local/CI run the same dependency set. Frontend ships on Vercel; backend image/runtime on Render.”

---

# PART F — CI/CD (GITHUB ACTIONS DEEP)

## F1. Definitions
- **CI (Continuous Integration):** every push/PR builds & tests automatically
- **CD (Continuous Delivery):** always ready to deploy with one click/approve
- **Continuous Deployment:** every green main goes to prod automatically

## F2. Why CI/CD
Catch bugs early, standardize builds, reduce “works on my laptop” deploys, enable fast rollback narrative, enforce review gates.

## F3. Typical pipeline stages

```
checkout → setup runtime → install deps → lint → test → build →
security scan (optional) → deploy staging → smoke test → deploy prod
```

## F4. GitHub Actions core concepts
| Concept | Meaning |
|---------|---------|
| Workflow | YAML in `.github/workflows/` |
| Trigger | `on: push`, `pull_request`, `schedule` |
| Job | Runs on a runner (Ubuntu VM) |
| Step | Shell or action |
| Action | Reusable unit (`actions/checkout`) |
| Artifact | Build outputs |
| Secret | Encrypted env in repo/org settings |
| Matrix | Test multiple versions |

## F5. Example workflow (explainable)

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]
jobs:
  build-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20' }
      - run: npm ci
      - run: npm test
      - run: npm run build
  deploy:
    needs: build-test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - name: Deploy
        run: echo "Deploy to EC2/Vercel/Render"
        env:
          DEPLOY_KEY: ${{ secrets.DEPLOY_KEY }}
```

## F6. Fail-fast & branch protection
- Require green checks before merge
- Require 1+ review
- Block direct commits to `main`

## F7. “Zero-downtime” claim — how to defend (Pramana)

You don’t need Kubernetes magic. Defend as:
1. Build artifact before switch
2. Health check new version
3. Restart/reload behind reverse proxy or replace instance with LB
4. Or PaaS rolling deploy
5. Rollback = redeploy previous artifact/commit

**Say:** “Our CI/CD prevents bad builds from reaching users; deploys are automated from main after PR checks, minimizing manual downtime windows.”

## F8. CD to different targets
| Target | Mechanism |
|--------|-----------|
| Vercel | Git integration / CLI |
| Render | Auto deploy from branch |
| EC2 | SSH + pull + restart, or CodeDeploy, or container pull |
| S3+CloudFront | Sync static site |

## F9. Caching in CI
Cache `node_modules` / pip wheels by lockfile hash → faster pipelines.

## F10. Secrets in Actions
Never echo secrets. Use `secrets.*`. Rotate if leaked. Prefer OIDC to cloud over long-lived keys when possible (advanced plus).

---

# PART G — AWS CORE (EC2, S3, IAM, VPC + MORE)

## G1. What is AWS?
Cloud provider: on-demand **compute, storage, networking, databases, security** billed as you go. Regions = geographic areas; AZs = isolated DCs inside a region.

**Interview line:**  
> “We pick a region for latency/compliance; multi-AZ for higher availability.”

---

## G2. EC2 — Elastic Compute Cloud (YOUR RESUME SKILL)

### Definition
Virtual servers (VMs) in AWS. You choose OS image (AMI), CPU/RAM (instance type), storage (EBS), networking (VPC/subnet), and firewall (security group).

### How it works (flow)
```
1. Launch instance from AMI (e.g., Amazon Linux / Ubuntu)
2. Attach security group (open 443, maybe 22)
3. SSH or SSM in
4. Install Docker/Node/Python / pull app
5. Run app as systemd service or container
6. Point domain / load balancer / Elastic IP
7. Scale: bigger instance (vertical) or more instances + LB (horizontal)
```

### Key related pieces
| Piece | Role |
|-------|------|
| **AMI** | Disk image template |
| **Instance type** | t3.micro, c6i… CPU/RAM profile |
| **EBS** | Persistent block disk for the VM |
| **Elastic IP** | Static public IPv4 (careful: cost if unused) |
| **Security Group** | Stateful firewall rules |
| **Key pair** | SSH authentication |
| **User data** | Startup script on first boot |

### EC2 vs Lambda vs PaaS (Render)
| | EC2 | Lambda | Render/Vercel |
|--|-----|--------|---------------|
| Control | Max | Least | Medium |
| Ops burden | You patch/restart | Event-driven | Platform manages much |
| Use | Long-running servers | Short tasks/APIs | Fast product shipping |

**Your Pramana story:** EC2 hosts long-running Node/Next app servers.

### Common EC2 failures
- SG blocked ports
- App bound to `127.0.0.1` instead of `0.0.0.0`
- Disk full on EBS
- OOM kills process
- Forgot to renew/attach Elastic IP after stop/start (public IP changes without EIP)

---

## G3. S3 — Simple Storage Service (YOUR RESUME SKILL)

### Definition
**Object storage**: store any file as an object with a **key** inside a **bucket**. Not a filesystem, not a database for queries.

### Core concepts
| Term | Meaning |
|------|---------|
| Bucket | Global namespace container (region-hosted) |
| Object | File bytes + metadata |
| Key | Path-like name `uploads/lead/a.pdf` |
| Prefix | “Folder” illusion |
| Versioning | Keep object history |
| Lifecycle | Transition to IA/Glacier or expire |
| Encryption | SSE-S3 / SSE-KMS |
| Static website hosting | Optional for SPAs (or use CloudFront) |

### How apps use S3
```
Client → Backend verifies auth
 → Backend uploads to S3 (SDK)
 → DB stores URL/key + metadata
 → Later: download via private access or pre-signed URL
```

### Pre-signed URL
Temporary signed link allowing upload/download without making bucket public. **Preferred** over public ACLs.

### S3 vs EBS vs EFS
| | S3 | EBS | EFS |
|--|----|-----|-----|
| Type | Object | Block (disk for one AZ instance) | Shared file system (NFS) |
| Access | HTTP API | Mounted to EC2 | Multi-EC2 mount |
| Use | PDFs, images, backups, static | OS disk, DB data on VM | Shared content |

### S3 consistency & durability (talking points)
- Designed for **11 nines** durability (marketing number interviewers know)
- Excellent for blobs; don’t run SQL on it

### Security mistakes to mention
- Public bucket with sensitive data
- Long-lived access keys on laptop
- No encryption / no versioning for critical assets

### Your line
> “S3 holds objects — media, uploads, artifacts. Postgres/Supabase holds relational state. EC2 never becomes our blob store.”

---

## G4. IAM — Identity and Access Management (CRITICAL)

### Definition
Who can do what on which resources.

### Building blocks
| Piece | Meaning |
|-------|---------|
| User | Long-lived human/service identity (prefer not embedding keys) |
| Group | Permission sets for users |
| Role | Assumable identity (EC2 instance role, Actions OIDC) — **best practice** |
| Policy | JSON allow/deny statements |
| MFA | Extra factor for humans |

### Policy intuition
```
Effect: Allow
Action: s3:PutObject
Resource: arn:aws:s3:::my-bucket/uploads/*
```

### Least privilege
Grant only required actions on required resources. Deny public `*` habits.

### Instance profile
EC2 assumes a role → app uses AWS SDK **without** hardcoded keys on disk. Magma-level answer.

---

## G5. VPC networking (enough to sound solid)

```
VPC (your private network, e.g. 10.0.0.0/16)
 ├── Public subnet → EC2 behind SG + maybe ALB; route to Internet Gateway
 └── Private subnet → DB/app without public IP; egress via NAT Gateway
```

| Component | Role |
|-----------|------|
| Subnet | AZ-scoped IP slice |
| IGW | Internet access for public subnets |
| NAT Gateway | Private subnet outbound internet |
| Route table | Where traffic goes |
| NACL | Subnet-level stateless firewall (extra) |
| SG | Instance-level stateful firewall |

**Prod pattern:** ALB public → app private → DB private.

---

## G6. Other AWS services worth naming

| Service | One-liner |
|---------|-----------|
| **ALB/NLB** | Load balancing HTTP/TCP |
| **RDS** | Managed Postgres/MySQL |
| **CloudFront** | CDN |
| **Route 53** | DNS |
| **CloudWatch** | Metrics, logs, alarms |
| **ECR** | Docker image registry |
| **ECS/Fargate** | Run containers without self-managing EC2 fleet |
| **EKS** | Managed Kubernetes |
| **Lambda** | Serverless functions |
| **SQS/SNS** | Queue / pub-sub |
| **Secrets Manager / SSM Parameter Store** | Secrets |
| **CloudFormation / CDK** | IaC native AWS |
| **WAF** | Web firewall |

**Map your stack honestly:**
- Pramana: EC2 + S3 (+ likely DNS/HTTPS)
- FinSight: Vercel + Render + Pinecone + OpenAI (multi-cloud/SaaS)
- Oceara designs: S3 for evidence files often

---

## G7. AWS CLI mental commands

```bash
aws s3 cp file s3://bucket/key
aws s3 ls s3://bucket
aws ec2 describe-instances
aws sts get-caller-identity   # who am I?
```

---

# PART H — DEPLOYMENT STRATEGIES & RELIABILITY

## H1. Environments
`local → staging → production`  
Separate secrets, data, and blast radius.

## H2. Deploy strategies

| Strategy | Idea | Downtime | Complexity |
|----------|------|----------|------------|
| Recreate | Kill old, start new | Yes | Low |
| Rolling | Replace subset gradually | Low | Medium |
| Blue/Green | Two environments; switch traffic | Near-zero | Medium |
| Canary | Small % traffic to new | Near-zero | Higher |
| Feature flags | Decouple deploy from release | Near-zero | App-level |

## H3. Rollback
Always keep previous artifact/image tag. Rollback = redeploy known-good. DB migrations need backward-compatible care.

## H4. Health checks
- **Liveness:** process up?
- **Readiness:** can accept traffic? (DB connected, keys present)
- FinSight `/health` returns configured/missing_env — readiness-like signal

## H5. Cold starts (Render free tier story)
SaaS sleeps → first request slow. Mitigate: ping/cron, upgrade plan, status banner, warm `/health` before demos.

## H6. Twelve-Factor App (know name + points that matter)
1. Codebase in git  
2. Explicit deps  
3. Config in **environment**  
4. Backing services as attached resources  
5. Build/release/run stages  
6. Stateless processes  
7. Port binding  
8. Concurrency via process model  
9. Disposability (fast start/stop)  
10. Dev/prod parity  
11. Logs as event streams  
12. Admin tasks as one-offs  

**Your line:** secrets & config via env on Render/Vercel/EC2 — never commit `.env`.

## H7. Stateless vs sticky sessions
Prefer JWT/redis session store so any instance can serve — needed for horizontal scale.

## H8. Backups & RPO/RTO
- **RPO:** how much data loss OK  
- **RTO:** how fast restore  
S3 versioning + DB automated snapshots = interview keywords.

## H9. FinSight split hosting design
```
Browser → Vercel (static SPA + /api rewrite) → Render (FastAPI) → OpenAI/Pinecone
```
Trade-off: simple, cheap, CORS eased by proxy; cold start & two vendors to monitor.

## H10. Pramana AWS design (speakable)
```
Users → DNS/HTTPS → EC2 app(s) → Supabase/Postgres
                      ↘ S3 objects
GitHub Actions → SSH/deploy or pull → restart service
```

---

# PART I — KUBERNETES (INTERVIEW-LEVEL, NOT FAKE EXPERT)

You may not run K8s daily — still know the model for Magma screens.

## I1. Why K8s
Orchestrate many containers: scheduling, restart, scale, service discovery, rolling updates across a cluster.

## I2. Core objects
| Object | Meaning |
|--------|---------|
| Pod | Smallest unit; one/more containers |
| Deployment | Declares replica Pods + rolling update |
| Service | Stable virtual IP / DNS to Pods |
| Ingress | HTTP routing from outside |
| ConfigMap | Non-secret config |
| Secret | Sensitive config (base64 — still need real secret mgmt) |
| Namespace | Virtual cluster slice |
| Node | Worker machine (EC2) |
| kubectl | CLI |

## I3. Mental flow
```
Deployment → creates ReplicaSet → creates Pods
Service selects Pods by labels → load balances
Ingress → Service → Pods
```

## I4. Probes
livenessProbe / readinessProbe — like health checks.

## I5. When you don’t need K8s
Solo apps on Render/Vercel/single EC2 — K8s would be overkill. **Say that.** Maturity signal.

---

# PART J — IaC, CONFIG, SECRETS

## J1. Infrastructure as Code
Define infra in files → reviewable, repeatable, versioned.
- **Terraform** — multi-cloud HCL
- **CloudFormation / CDK** — AWS-native
- **Pulumi** — code as IaC

Benefit: no clickops drift; PR for infra changes.

## J2. Desired state
IaC tools reconcile actual cloud → desired config.

## J3. Secrets management hierarchy (good → better)
1. ❌ Secrets in git  
2. Env vars in host dashboard  
3. GitHub Actions secrets  
4. AWS Secrets Manager / SSM + IAM roles  
5. Short-lived credentials via OIDC  

## J4. Config per environment
`NODE_ENV`, `DATABASE_URL`, feature flags — inject at runtime, not build-time when possible (esp. secrets).

---

# PART K — OBSERVABILITY, SECURITY, COST

## K1. Observability pillars
| Pillar | Examples |
|--------|----------|
| Logs | app stdout, CloudWatch, journald |
| Metrics | CPU, latency p95, error rate |
| Traces | request across services |

**Golden signals:** latency, traffic, errors, saturation (Google SRE).

## K2. Alerting
Alert on symptoms users feel (error rate ↑, latency ↑), not only CPU. Avoid noisy alerts.

## K3. Structured logging
JSON logs with request_id — FinSight-style timestamps/modules help Render debugging.

## K4. Security basics for DevOps interviews
- Least privilege IAM  
- Private DB subnets  
- HTTPS everywhere  
- Dependency scanning  
- Don’t run containers as root  
- Rotate keys  
- WAF / rate limits for public APIs  
- Security groups not `0.0.0.0/0` on SSH  
- Secrets scanning in CI  

## K5. OWASP top risks you should name (app+ops)
Injection, broken auth, sensitive data exposure, misconfig (open S3!), SSRF — misconfig is DevOps-heavy.

## K6. Cost control
- S3 lifecycle rules  
- Right-size EC2  
- Turn off idle staging  
- CloudWatch budgets/alarms  
- CDN to cut origin bandwidth  

## K7. Reliability vocabulary
| Term | Meaning |
|------|---------|
| Availability | % uptime |
| SLA/SLO/SLI | Agreement / objective / indicator |
| MTTR | Mean time to recover |
| Blast radius | How much breaks if X fails |
| Graceful degradation | FinSight degraded mode without keys |

---

# PART L — 120+ Q&A, CHEAT SHEETS, WHITEBOARDS, 14-DAY PLAN

## L1. LINUX Q&A

**Q1. How do you check if a port is open on a server?**  
A: `ss -tulpn | grep :8000` or `curl localhost:8000`; from outside test SG/firewall too.

**Q2. Disk full — how do you find culprits?**  
A: `df -h` then `du -sh /*` drill down; check logs/`/var/lib/docker`.

**Q3. Difference chmod 644 vs 755?**  
A: 644 file rw-r--r--; 755 rwxr-xr-x (dirs/scripts need execute).

**Q4. SIGTERM vs SIGKILL?**  
A: TERM asks graceful shutdown; KILL cannot be caught.

**Q5. How do you follow live logs?**  
A: `tail -f` or `journalctl -u service -f` or `docker logs -f`.

**Q6. What is load average?**  
A: Queue length of runnable processes — interpret with CPU count.

**Q7. How to find process using CPU?**  
A: `top`/`htop`, sort by CPU; `ps aux --sort=-%cpu`.

**Q8. What is PATH?**  
A: Dirs searched for executables.

**Q9. Soft link vs hard link?**  
A: Soft → pointer to path; hard → same inode (no dirs usually).

**Q10. How debug “permission denied”?**  
A: Check owner/group/`ls -l`, execute bits, SELinux/AppArmor rare, mount flags.

---

## L2. GIT Q&A

**Q11. Git vs GitHub?**  
A: Git = VCS; GitHub = hosting + PR + Actions.

**Q12. Merge vs rebase?**  
A: Merge preserves history topology; rebase replays commits linear — don’t rebase shared main.

**Q13. How undo a commit already pushed?**  
A: Prefer `git revert` (new commit). Avoid `reset --hard` + force on shared branches.

**Q14. What is a PR?**  
A: Proposed merge with review + CI checks.

**Q15. Detached HEAD?**  
A: HEAD points at commit not branch tip — rebase/checkout side effect.

**Q16. git stash?**  
A: Temporarily shelf uncommitted changes.

**Q17. Squash merge why?**  
A: Clean main history one commit per feature.

**Q18. How avoid committing secrets?**  
A: `.gitignore`, pre-commit hooks, secret scanning, never stage `.env`.

**Q19. Fast-forward merge?**  
A: Branch tip can move linearly without merge commit.

**Q20. Conflict resolution process?**  
A: Open conflicted files, fix markers, `add`, continue merge/rebase.

---

## L3. NETWORKING / HTTP Q&A

**Q21. What happens when you type a URL?**  
A: DNS → TCP → TLS → HTTP request → server → response.

**Q22. HTTP vs HTTPS?**  
A: HTTPS = HTTP over TLS encryption + identity via certs.

**Q23. 502 vs 504?**  
A: 502 bad upstream response; 504 upstream timed out.

**Q24. What is DNS?**  
A: Resolves names to IPs (and more record types).

**Q25. What is a reverse proxy?**  
A: Proxy that receives client requests and forwards to backends (Nginx).

**Q26. What is CORS?**  
A: Browser enforces cross-origin read restrictions unless server allows.

**Q27. TCP vs UDP?**  
A: TCP reliable ordered; UDP fast unreliable (DNS/video often).

**Q28. What is TLS termination?**  
A: Decrypt HTTPS at LB/proxy; often HTTP inside private network.

**Q29. Security group vs NACL?**  
A: SG instance stateful; NACL subnet stateless.

**Q30. Why bind to 0.0.0.0 in containers?**  
A: Listen on all interfaces so host port mapping works; 127.0.0.1 only local.

---

## L4. DOCKER Q&A

**Q31. Image vs container?**  
A: Image template; container running instance.

**Q32. What is a Dockerfile instruction layer?**  
A: Each RUN/COPY creates a cached layer.

**Q33. Why order matters in Dockerfile?**  
A: Maximize cache hits — deps before code.

**Q34. CMD vs ENTRYPOINT?**  
A: ENTRYPOINT fixed executable; CMD default args (nuances exist).

**Q35. How persist DB data?**  
A: Named volumes / bind mounts.

**Q36. docker-compose purpose?**  
A: Multi-container apps with networking/env declared.

**Q37. Container vs VM?**  
A: Shared kernel vs guest OS; lighter/faster vs stronger isolation.

**Q38. How debug crashing container?**  
A: `docker logs`, `docker run` with shell override, check exit code, health.

**Q39. Why multi-stage builds?**  
A: Build tools in stage 1; tiny runtime image stage 2.

**Q40. Should secrets be in images?**  
A: Never — inject at runtime via env/secret mounts.

**Q41. What is registry?**  
A: Image storage (Docker Hub, ECR, GHCR).

**Q42. Port mapping `-p 8000:8000`?**  
A: Host:container port publish.

---

## L5. CI/CD Q&A

**Q43. CI vs CD?**  
A: CI = integrate/test often; CD = deliver/deploy continuously.

**Q44. What triggers your pipeline?**  
A: PR/push to main typically.

**Q45. Why fail PR on red tests?**  
A: Protect main & production.

**Q46. What are GitHub Actions secrets?**  
A: Encrypted vars injected at runtime to workflows.

**Q47. Artifact?**  
A: Stored build output between jobs/for download.

**Q48. How achieve near zero downtime?**  
A: Rolling/blue-green/canary + health checks + reverse proxy/LB.

**Q49. Rollback strategy?**  
A: Redeploy previous image/commit; keep migrations compatible.

**Q50. What is a runner?**  
A: VM/machine executing workflow jobs.

**Q51. Matrix builds?**  
A: Same job across Node 18/20 etc.

**Q52. OIDC deploy advantage?**  
A: Short-lived cloud creds; no static AWS keys in GitHub.

---

## L6. AWS EC2 / S3 / IAM Q&A

**Q53. What is EC2?**  
A: Rentable virtual machines in AWS.

**Q54. What is an AMI?**  
A: Machine image to launch instances.

**Q55. Instance stopped vs terminated?**  
A: Stop keeps EBS (no EC2 compute billing same way); terminate destroys by default.

**Q56. Why Elastic IP?**  
A: Stable public IP across stop/start.

**Q57. What is S3?**  
A: Object storage — buckets/objects/keys.

**Q58. S3 vs EBS?**  
A: Object API vs block disk attached to instance.

**Q59. Pre-signed URL?**  
A: Temporary authorized object access without public bucket.

**Q60. How secure S3?**  
A: Block public access, IAM least privilege, encryption, versioning, access logs.

**Q61. What is IAM role for EC2?**  
A: Instance assumes role; SDK gets temporary creds — no keys on disk.

**Q62. What is least privilege?**  
A: Minimal actions on minimal resources.

**Q63. Security group stateful meaning?**  
A: Allow inbound response traffic automatically for established connections.

**Q64. AZ vs Region?**  
A: Region geographic; AZ isolated DC inside region.

**Q65. Vertical vs horizontal scaling?**  
A: Bigger box vs more boxes + LB.

**Q66. What is EBS?**  
A: Persistent block storage for EC2.

**Q67. CloudFront purpose?**  
A: CDN cache at edge.

**Q68. RDS vs self-managed Postgres on EC2?**  
A: RDS managed backups/patching/failover options; EC2 more control/ops.

**Q69. How do you store secrets on AWS properly?**  
A: Secrets Manager/SSM + IAM; not S3 public; not git.

**Q70. What is VPC?**  
A: Isolated virtual network for your resources.

---

## L7. DEPLOY / RELIABILITY Q&A

**Q71. Blue-green deploy?**  
A: Two envs; switch traffic when green healthy.

**Q72. Canary?**  
A: Small traffic % to new version; watch metrics; then promote.

**Q73. Health check vs ready check?**  
A: Alive vs ready for traffic (deps OK).

**Q74. What is cold start?**  
A: Idle free tier wakes slowly (Render story).

**Q75. 12-factor config rule?**  
A: Config/secrets in environment.

**Q76. Stateless app why?**  
A: Any instance can serve; easier scale/restart.

**Q77. MTTR?**  
A: Mean time to recovery.

**Q78. RPO vs RTO?**  
A: Data loss tolerance vs restore time tolerance.

**Q79. Graceful degradation?**  
A: Serve partial function when deps fail (FinSight degraded health).

**Q80. Feature flag vs deploy?**  
A: Ship code off; enable later safely.

---

## L8. KUBERNETES Q&A (LIGHT BUT CORRECT)

**Q81. What is a Pod?**  
A: Smallest deployable unit wrapping container(s).

**Q82. Deployment vs Pod?**  
A: Deployment manages replicas & rolling updates of Pods.

**Q83. Service why?**  
A: Stable networking to changing Pods.

**Q84. Ingress?**  
A: L7 HTTP routing into cluster services.

**Q85. ConfigMap vs Secret?**  
A: Non-sensitive vs sensitive config objects.

**Q86. When not to use K8s?**  
A: Single small apps — PaaS/EC2 simpler (say this!).

**Q87. kubectl get pods?**  
A: List pods in namespace.

**Q88. Rolling update in K8s?**  
A: Deployment gradually replaces pods; can pause/rollback.

---

## L9. SECURITY / OBS Q&A

**Q89. How prevent secret leaks?**  
A: Ignore files, scanners, vault/IAM roles, rotate.

**Q90. Public S3 risk?**  
A: Data breach via misconfig — common incident class.

**Q91. Why HTTPS everywhere?**  
A: Confidentiality + integrity + trust.

**Q92. Rate limiting why?**  
A: Abuse/cost/DoS protection.

**Q93. Three pillars of observability?**  
A: Logs, metrics, traces.

**Q94. Golden signals?**  
A: Latency, traffic, errors, saturation.

**Q95. Structured logging benefit?**  
A: Searchable fields, correlate request_id.

**Q96. Dependency vulnerability process?**  
A: Lockfiles, audits, Dependabot, patch CVEs.

---

## L10. SCENARIO QUESTIONS (SPEAK IN FLOWS)

**Q97. Site returns 502 after deploy — steps?**  
A: Check LB/proxy upstream; app listening?; recent release rollback; logs; health; DNS.

**Q98. CI green but prod broken — why?**  
A: Env differences, missing secrets, data migrations, train-serve… for apps: config drift, node version, incomplete artifact.

**Q99. Design CI/CD for Node app on EC2?**  
A: PR tests → merge main → Actions SSH/OIDC → pull image/artifact → systemd restart → curl health → slack notify → rollback job.

**Q100. Design file upload architecture?**  
A: Client → API auth → pre-signed S3 PUT → DB metadata → virus scan async → CloudFront read.

**Q101. How separate staging/prod?**  
A: Separate accounts or at least separate VPCs/buckets/DBs/secrets; no shared prod data in staging.

**Q102. Explain FinSight production path.**  
A: Vercel SPA → `/api` rewrite → Render FastAPI container/service → OpenAI/Pinecone; env secrets; `/health` for readiness; Docker for parity.

**Q103. Explain Pramana production path.**  
A: GitHub PR+Actions → deploy to EC2 → app talks to Supabase/Postgres + S3; SG/HTTPS; branch protection.

**Q104. How handle DB migrations in CD?**  
A: Expand-contract migrations; migrate before app needing new cols; avoid irreversible drops in same release.

**Q105. Incident: CPU 100%.**  
A: Identify process, recent deploy, traffic spike, infinite loop, scale out/up, rollback, add rate limit.

**Q106. Incident: sudden S3 cost spike.**  
A: Check access logs, misconfig public crawl, lifecycle missing, unexpected large uploads.

**Q107. How add HTTPS on EC2?**  
A: ALB + ACM cert, or Nginx + Let’s Encrypt (certbot).

**Q108. Blue/green with S3 static site?**  
A: Two prefixes/buckets + CloudFront switch or versioned deploy invalidate carefully.

**Q109. What is Infrastructure as Code?**  
A: Declarative/versioned infra (Terraform) reviewed like code.

**Q110. Immutable infrastructure?**  
A: Replace servers/images instead of long-lived snowflake patching.

---

## L11. MORE RAPID FIRE (111–130)

**Q111. What is a CDN?** Edge cache for static/dynamic acceleration.  
**Q112. What is horizontal autoscaling?** Add/remove instances on metrics.  
**Q113. What is sticky session?** LB pins client to instance — avoid if possible.  
**Q114. What is IaC drift?** Manual console changes diverge from code.  
**Q115. What is canary analysis?** Compare metrics old vs new before full roll.  
**Q116. What is a sidecar?** Helper container beside app (proxy/agent).  
**Q117. What is GitOps?** Desired state in git; operator syncs cluster.  
**Q118. What is blue-green DB difficulty?** Schema compatibility hardest part.  
**Q119. What is chaos engineering?** Controlled failure injection to test resilience.  
**Q120. What is rate of deployment as health metric?** Elite teams deploy often with low failure (DORA).  
**Q121. DORA metrics?** Deployment freq, lead time, change fail rate, MTTR.  
**Q122. What is a liveness probe fail effect?** Restart container/pod.  
**Q123. Readiness fail effect?** Remove from Service endpoints.  
**Q124. Why pin dependency versions?** Reproducible builds.  
**Q125. What is SBOM?** Software bill of materials — supply chain visibility.  
**Q126. What is zero trust?** Never trust network location alone; verify always.  
**Q127. Bastion host?** Controlled SSH entry to private fleet.  
**Q128. SSM Session Manager benefit?** SSH without opening port 22.  
**Q129. What is N+1 hosting mistake?** Single EC2 no backup AZ — SPOF.  
**Q130. How show DevOps seniority as junior?** Speak trade-offs, failure modes, observability, security — not tool name-drops.

---

## L12. WHITEBOARD DIAGRAMS (PRACTICE)

### CI/CD
```
Dev → PR → GitHub Actions (lint/test/build)
         → merge main
         → Deploy (Vercel/Render/EC2)
         → Health check → Ready
```

### Pramana AWS
```
User → HTTPS → EC2 App → Supabase/Postgres
                 ↘ S3
Actions → deploy → EC2
```

### FinSight
```
User → Vercel Frontend
         └ /api proxy → Render Backend → OpenAI
                                      → Pinecone
```

### Secure upload
```
User → API → pre-signed URL → S3
API → save metadata → DB
```

### VPC sketch
```
Internet → IGW → Public subnet (ALB)
                → Private subnet (App)
                → Private subnet (DB)
```

---

## L13. COMMAND / CONCEPT CHEAT SHEET

```
# Linux triage
df -h | free -h | top | ss -tulpn | journalctl -u svc -f | curl -I localhost

# Docker
build → run -p → logs -f → exec -it → compose up

# Git
branch → commit → push → PR → review → CI → merge → deploy

# AWS map
EC2=compute | S3=objects | IAM=permissions | VPC=network | SG=firewall
ALB=traffic | RDS=managed DB | CloudWatch=obs | ECR=images

# Deploy strategies
recreate | rolling | blue-green | canary

# Security mantra
least privilege | secrets out of git | HTTPS | private DB | no 777
```

---

## L14. METRICS / CLAIMS YOU CAN DEFEND

| Claim | Defend as |
|-------|-----------|
| AWS EC2/S3 | Compute for apps; object storage for files |
| GitHub Actions CI/CD | PR checks + automated deploy path from main |
| Zero-downtime framing | Health-checked automated deploys + PR gates reducing bad releases |
| Docker | Reproducible FinSight backend runtime |
| Vercel/Render | Managed hosting split FE/BE with proxy |
| Cold start handling | `/health` + status banner + wake strategy |

---

## L15. 14-DAY DEVOPS STUDY PLAN

| Day | Focus | Exit test |
|-----|-------|-----------|
| 1 | Linux commands + permissions | Debug script from memory |
| 2 | Git + PR workflow | Explain merge vs rebase + revert |
| 3 | HTTP/DNS/TLS/CORS | Narrate URL→response + FinSight CORS fix |
| 4 | Docker + compose | Draw image vs container; read a Dockerfile |
| 5 | CI/CD + Actions YAML | Write a PR pipeline on paper |
| 6 | EC2 deep + systemd | Launch story: AMI→SG→deploy→health |
| 7 | S3 + IAM + pre-signed | Upload architecture whiteboard |
| 8 | VPC + SG + LB | Sketch public/private subnets |
| 9 | Deploy strategies + 12-factor | Blue/green vs canary trade-offs |
| 10 | K8s core objects | Pod/Deployment/Service in 3 minutes |
| 11 | Observability + incidents | 502 / disk full / CPU 100% runbooks |
| 12 | Security + secrets | Least privilege rant + anti-patterns |
| 13 | 130 Q&A rapid fire | Redo misses |
| 14 | Full mock | Pramana + FinSight deploys + 15 random Qs |

**Daily habit:** 10 commands from memory + 1 architecture redraw + 10 Qs.

---

## L16. FINAL MINDSET

You crack DevOps interviews by **debugging narratives**, not by listing 40 tools.

Always end answers with:
1. How you’d monitor it  
2. How you’d roll back  
3. What you’d secure differently at larger scale  

**Link everything to:**
- Pramana → EC2, S3, Actions, PR hygiene  
- FinSight → Docker, Vercel/Render, health, proxy, cold start  
- Oceara → S3 evidence / env secrets discipline  

*— End of DevOps Interview Bible —*  
*If you can teach this file, Magma-level DevOps screening won’t scare you.*
