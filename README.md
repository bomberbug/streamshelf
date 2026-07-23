# StreamShelf — Media Catalog & Search Service

A full-stack media catalog service: browse, search, and filter a movie/TV catalog,
and maintain a personal watchlist. Built with a FastAPI backend, a Vue 3 frontend,
PostgreSQL/SQLite storage, and Redis caching on hot search queries.

## Features

- **Catalog search API** — full-text search over titles/descriptions with genre,
  type (movie/show), and release-year filters, sorting, and offset pagination.
- **Redis caching** — search results cached with a short TTL, keyed by the
  normalized query string. Degrades gracefully: if Redis is unreachable the API
  serves uncached responses instead of failing.
- **JWT authentication** — register/login with PBKDF2-hashed passwords and
  stateless bearer-token auth.
- **Per-user watchlist** — add/remove titles, unique-constrained per user.
- **Tested** — pytest suite covering search, filters, pagination, auth flows,
  and watchlist ownership rules (runs against an in-memory SQLite DB with
  caching disabled).

## Architecture

```
frontend (Vue 3 + Vite)
   │  fetch /api/*
   ▼
FastAPI app ──► Redis (search cache, TTL 60s, optional)
   │
   ▼
SQLAlchemy ORM ──► PostgreSQL (prod) / SQLite (dev, default)
```

- `backend/app/main.py` — app factory, CORS, router registration
- `backend/app/models.py` — `User`, `Title`, `WatchlistItem` ORM models
- `backend/app/routers/` — `titles`, `watchlist`, `auth` endpoints
- `backend/app/cache.py` — thin Redis wrapper with graceful fallback
- `backend/app/security.py` — password hashing + JWT issue/verify
- `backend/seed.py` — loads ~30 sample titles

## Running locally

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python seed.py            # creates dev.db (SQLite) and seeds sample titles
uvicorn app.main:app --reload
```

API docs at http://127.0.0.1:8000/docs

Optional env vars:

| Variable       | Default                  | Purpose                          |
|----------------|--------------------------|----------------------------------|
| `DATABASE_URL` | `sqlite:///./dev.db`     | Set to a PostgreSQL URL in prod  |
| `REDIS_URL`    | `redis://localhost:6379` | Search cache (optional)          |
| `SECRET_KEY`   | dev value                | JWT signing key — set in prod    |

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Vite proxies `/api` to the backend on port 8000 (see `vite.config.js`).

### Tests

```bash
cd backend
pytest -v
```

## API overview

| Method | Path                    | Auth | Description                              |
|--------|-------------------------|------|------------------------------------------|
| GET    | `/api/titles`           | –    | Search/filter/paginate the catalog       |
| GET    | `/api/titles/{id}`      | –    | Title detail                             |
| POST   | `/api/auth/register`    | –    | Create account                           |
| POST   | `/api/auth/login`       | –    | Get JWT access token                     |
| GET    | `/api/watchlist`        | JWT  | Current user's watchlist                 |
| POST   | `/api/watchlist/{id}`   | JWT  | Add a title                              |
| DELETE | `/api/watchlist/{id}`   | JWT  | Remove a title                           |

Example search:

```
GET /api/titles?search=space&genre=Sci-Fi&type=movie&year_from=2010&sort=year_desc&page=1&page_size=12
```
