# SkillSwap Backend

Production-ready FastAPI backend for the SkillSwap peer-to-peer learning platform.

## Stack

- **Python 3.12** + **FastAPI**
- **PostgreSQL** (async via asyncpg)
- **Redis** (cache, session store, queues)
- **JWT** (access + refresh), **bcrypt**
- **WebSockets** (real-time messaging)
- Clean architecture: **controllers → services → repositories**, DTOs (Pydantic), middleware

## Quick start

### Local (no Docker)

```bash
# Create venv and install
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt

# Set env (copy .env.example to .env)
# Start PostgreSQL and Redis, then:
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Docker

```bash
docker-compose up -d
# API: http://localhost:8000
# Health: http://localhost:8000/health
```

## Project structure

```
backend/
├── app/
│   ├── config/          # Settings (env-based)
│   ├── controllers/     # (Optional; route handlers live in routes)
│   ├── core/            # JWT, password hashing
│   ├── middleware/      # Auth deps, rate limit, error handling
│   ├── models/          # SQLAlchemy models
│   ├── repositories/    # Data access
│   ├── routes/          # API + WebSocket endpoints
│   ├── schemas/         # Pydantic DTOs
│   ├── services/        # Business logic
│   ├── utils/           # Redis client, etc.
│   ├── websocket/       # Connection manager
│   ├── database.py
│   └── main.py
├── docs/                # ER diagram, scalability, security
├── scripts/             # init_schema.sql
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env.example
```

## API overview

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/register` | Register |
| POST | `/api/v1/auth/login` | Login (returns access + refresh) |
| POST | `/api/v1/auth/refresh` | Refresh token |
| GET | `/api/v1/users/:id` | Get user (public) |
| PUT | `/api/v1/users/:id` | Update profile (owner/admin) |
| POST | `/api/v1/skills` | Create skill |
| GET | `/api/v1/skills` | List skills (search) |
| POST | `/api/v1/users/:id/skills` | Add user skill (teach/learn) |
| GET | `/api/v1/matches?skill=...&location=...` | Match teachers (paginated) |
| POST | `/api/v1/sessions` | Request session |
| GET | `/api/v1/sessions` | List my sessions |
| PUT | `/api/v1/sessions/:id/status` | Confirm/cancel session |
| POST | `/api/v1/reviews` | Leave review |
| GET | `/api/v1/users/:id/reviews` | List reviews for user |
| GET | `/api/v1/notifications` | List notifications |
| PUT | `/api/v1/notifications/:id/read` | Mark read |
| WS | `/api/v1/ws?token=...` | WebSocket (message:send, message:receive, user:online) |

## Database

- Schema: `scripts/init_schema.sql` (reference; tables created by SQLAlchemy `init_db()` or Alembic).
- ER diagram: `docs/ER_DIAGRAM.md`.
- Indexing and FKs described in the schema and scalability doc.

## Security & scaling

- **Security**: Input validation (Pydantic), bcrypt, JWT, rate limiting, CORS, HTTPS in prod. See `docs/SCALABILITY_AND_SECURITY.md`.
- **Scalability**: Read replicas, Redis cache, horizontal API and WebSocket (Redis Pub/Sub), background workers. Same doc.

## Optional: Alembic

```bash
pip install alembic
alembic init alembic
# Point alembic to app.models.Base and DATABASE_URL (sync URL for migrations).
alembic revision --autogenerate -m "initial"
alembic upgrade head
```

## License

Proprietary / MIT as per project.
