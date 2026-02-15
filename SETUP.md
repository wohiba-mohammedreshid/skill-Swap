# SkillSwap – Setup from Scratch

Follow these steps in order. Choose **Option A** (local tools) or **Option B** (Docker).

---

## Prerequisites

### Option A: Local development (install on your machine)

1. **Node.js 18+** (for the frontend)  
   - Download: https://nodejs.org/  
   - Check: `node -v` and `npm -v`

2. **Python 3.11 or 3.12** (for the backend)  
   - Download: https://www.python.org/downloads/  
   - Check: `python --version` or `py -3.12 --version` (Windows)

3. **PostgreSQL 14+**  
   - Download: https://www.postgresql.org/download/  
   - During install, set a password for the `postgres` user and note the port (default `5432`).  
   - Check: `psql -U postgres -c "SELECT 1"` (or use pgAdmin)

4. **Redis**  
   - Windows: https://github.com/microsoftarchive/redis/releases or use WSL/Docker for Redis.  
   - Mac: `brew install redis` then `brew services start redis`.  
   - Check: `redis-cli ping` → `PONG`

### Option B: Docker only

- Install **Docker Desktop**: https://www.docker.com/products/docker-desktop/  
- Check: `docker -v` and `docker-compose -v`

---

## Step 1: Get the project

```bash
# If you already have the folder (e.g. skillswap on your machine):
cd c:\Users\Luil\skillswap

# If cloning from git later:
# git clone <your-repo-url> skillswap
# cd skillswap
```

You should see folders: `app/`, `components/`, `lib/` (frontend) and `backend/` (API).

---

## Step 2: Backend setup

### 2.1 Create a virtual environment (Option A only)

**Windows (PowerShell):**

```powershell
cd c:\Users\Luil\skillswap\backend
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```cmd
cd c:\Users\Luil\skillswap\backend
py -3.12 -m venv venv
venv\Scripts\activate.bat
```

**Mac/Linux:**

```bash
cd skillswap/backend
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in the prompt.

### 2.2 Install Python dependencies

```bash
# Still in backend/ with venv active
pip install -r requirements.txt
```

### 2.3 Create the database (Option A – local PostgreSQL)

1. Open PostgreSQL (pgAdmin, `psql`, or any client).

2. Create a database and user:

```sql
CREATE USER skillswap WITH PASSWORD 'skillswap';
CREATE DATABASE skillswap OWNER skillswap;
-- If your Postgres uses scram-sha-256 and you get auth errors, you may need to grant privileges:
GRANT ALL PRIVILEGES ON DATABASE skillswap TO skillswap;
```

### 2.4 Environment file for the backend

1. In the `backend` folder, copy the example env file:

   - **Windows:**  
     `copy .env.example .env`  
   - **Mac/Linux:**  
     `cp .env.example .env`

2. Edit `backend/.env` and set at least:

```env
# Use your real Postgres password if you didn’t use 'skillswap'
DATABASE_URL=postgresql+asyncpg://skillswap:skillswap@localhost:5432/skillswap
REDIS_URL=redis://localhost:6379/0
JWT_SECRET_KEY=your-secret-key-use-openssl-rand-hex-32-in-production
DEBUG=true
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

- If Postgres is on another host/port, change `localhost` and `5432`.  
- If Redis is on another port, change `6379`.

### 2.5 Run the backend (Option A)

```bash
# From backend/ with venv active
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- API: http://localhost:8000  
- Health: http://localhost:8000/health  
- Docs (if DEBUG=true): http://localhost:8000/api/docs  

Tables are created automatically on first run (via `init_db`).

---

## Step 3: Frontend setup

Use a **new terminal** (leave the backend running).

### 3.1 Install Node dependencies

**Windows:**

```powershell
cd c:\Users\Luil\skillswap
npm install
```

**Mac/Linux:**

```bash
cd skillswap
npm install
```

### 3.2 Run the frontend

```bash
npm run dev
```

- App: http://localhost:3000  

The frontend currently uses **mock data** (no API URL in code yet). To point it at your backend later, set `NEXT_PUBLIC_API_URL=http://localhost:8000` in a `.env.local` in the project root and use it in fetch calls.

---

## Step 4: Run everything with Docker (Option B)

If you prefer not to install Python, Node, Postgres, or Redis locally:

```bash
cd c:\Users\Luil\skillswap\backend
docker-compose up -d
```

This starts:

- **API** at http://localhost:8000  
- **PostgreSQL** on 5432 (user/pass/db: skillswap/skillswap/skillswap)  
- **Redis** on 6379  

To run the frontend with Docker you’d add a `Dockerfile` and service in `docker-compose` for the Next.js app; for local dev, use Step 3 in a separate terminal (with Node installed) so you can keep using `npm run dev`.

---

## Quick checklist

| Step | What to do | How to check |
|------|------------|--------------|
| 1 | Be in project folder `skillswap` | `dir` shows `app`, `backend`, `package.json` |
| 2a | Backend: venv + `pip install -r requirements.txt` | `pip list` shows fastapi, sqlalchemy, etc. |
| 2b | Postgres: create DB and user | `psql -U skillswap -d skillswap -c "SELECT 1"` |
| 2c | Backend: copy `.env.example` → `.env` and edit | `backend/.env` exists and has correct URLs |
| 2d | Backend: run `uvicorn app.main:app --reload --port 8000` | http://localhost:8000/health → `{"status":"ok"}` |
| 3a | Frontend: `npm install` | `node_modules` exists |
| 3b | Frontend: `npm run dev` | http://localhost:3000 shows SkillSwap |

---

## Troubleshooting

- **“npm not found”**  
  Install Node from https://nodejs.org/ and restart the terminal.

- **“python/py not found”**  
  Install Python and ensure “Add to PATH” is checked. On Windows you can use `py -3.12`.

- **“password authentication failed” (Postgres)**  
  Fix the password in `DATABASE_URL` in `backend/.env`, or create the user with that password in PostgreSQL.

- **“Connection refused” (Redis)**  
  Start Redis: e.g. `redis-server` or `brew services start redis`. On Windows, use WSL or run Redis in Docker.

- **CORS errors in browser**  
  Ensure `CORS_ORIGINS` in `backend/.env` includes your frontend origin (e.g. `http://localhost:3000`).

- **Tables don’t exist**  
  Start the backend once; it runs `init_db()` and creates tables. If you use migrations later (e.g. Alembic), run `alembic upgrade head` instead.
