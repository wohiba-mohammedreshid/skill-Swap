# SkillSwap Backend – Scalability & Security

## Scalability (1M users, 10k concurrent)

### Bottlenecks and mitigations

| Area | Bottleneck | Mitigation |
|------|------------|------------|
| **DB writes** | Single primary | Async I/O (asyncpg), connection pooling (pool_size/max_overflow), batch where possible |
| **DB reads** | Heavy match/search queries | Read replicas for GET /matches, GET /skills, GET /sessions; caching (see below) |
| **Auth** | JWT validation on every request | Stateless JWT; optional short-lived Redis cache for revoked tokens (refresh token rotation) |
| **WebSockets** | Single-node connection list | Redis Pub/Sub for multi-node: publish `message:receive` to channel by user_id; each node subscribes to its users |
| **Matching** | Complex query + sort | Indexes (skill_type, rating, location); consider Elasticsearch/OpenSearch for full-text and geo later |
| **Notifications** | Blocking email/send | Queue (Redis List or Celery): worker consumes and sends email / push |

### Horizontal scaling

- **API**: Run multiple FastAPI workers (e.g. Gunicorn + Uvicorn workers) behind a load balancer. No in-memory state; JWT and DB/Redis are shared.
- **WebSockets**: Sticky sessions (cookie or LB hash) so a client stays on the same app instance, or use Redis Pub/Sub so any instance can forward messages to the right node.
- **Background jobs**: Celery (or ARQ) with Redis as broker. Workers scale independently.

### Read replicas

- Point read-only queries to a replica (e.g. `database_replica_url`). Use a router or dependency that selects primary vs replica per operation.
- Replication lag: acceptable for matches, skills, public profiles; avoid for “my sessions” if strong consistency is required (then use primary).

### Caching strategy

- **Redis**:
  - Session store: optional (e.g. refresh token blacklist or rate limit counters).
  - Match results: cache key `match:{skill}:{location}:{page}` TTL 1–5 min.
  - User public profile: `user:{id}:public` TTL 5–10 min; invalidate on PUT /users/:id.
- **HTTP**: Cache-Control for public GETs (e.g. list skills) where appropriate.

### Optimized query examples

- **Matches**: Index on (skill_id, skill_type) in user_skills + user.rating, user.location. Filter and sort in DB; paginate with LIMIT/OFFSET or keyset.
- **Sessions for user**: Index (teacher_id, scheduled_at) and (learner_id, scheduled_at). Range query for “my upcoming sessions”.
- **Conflict check**: Query sessions for teacher in time window; overlap check in app or with SQL (OVERLAP / range types).

---

## Security

### Input validation

- All request bodies and path/query params use **Pydantic** (schemas). This prevents invalid types and enforces bounds (e.g. rating 1–5, page_size max).
- Sanitize free text (reviews, messages) for **XSS**: store as plain text; escape on render on frontend. Optional: strip HTML or allow a safe subset (e.g. Markdown only).

### SQL injection

- **SQLAlchemy ORM** and parameterized queries only. No raw SQL with string interpolation.

### Passwords

- **bcrypt** (passlib) with configurable rounds (e.g. 12). No plain-text or weak hashes.

### HTTPS

- Enforce TLS in production (redirect HTTP → HTTPS). Set `Secure` on cookies if used. Typically done at reverse proxy (Nginx, cloud LB).

### Rate limiting

- **SlowAPI** (or similar) per IP (or per user_id when authenticated). Apply to auth endpoints (e.g. 5/min for login) and to global API (e.g. 60/min per IP).
- Store counters in **Redis** when running multiple instances so limits are global.

### JWT

- **Access token**: short-lived (e.g. 30 min). Stored in memory or httpOnly cookie.
- **Refresh token**: longer-lived (e.g. 7 days), stored securely; rotate on use and optionally blacklist old one in Redis.
- **Secret**: Strong random key in env; never commit.

### RBAC

- **User** and **Admin**. Admin can manage users/sessions if you add such endpoints. Enforce in dependencies (e.g. `get_current_user` + role check) and in services where needed.

### CORS

- Restrict `allow_origins` to your frontend domains in production. No wildcard when credentials are used.

---

## Deployment (Docker + cloud)

- **Dockerfile**: Multi-stage build; run with `uvicorn app.main:app --host 0.0.0.0 --port 8000`.
- **docker-compose**: Services for `app`, `postgres`, `redis`. Env from `.env`. Optional `worker` service for Celery.
- **Cloud**: Run containers on ECS, Cloud Run, or EKS. Use managed PostgreSQL and Redis (e.g. RDS, ElastiCache). Secrets from env or a secret manager (e.g. AWS Secrets Manager, Vault).
