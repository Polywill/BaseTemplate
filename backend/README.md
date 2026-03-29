# Backend (FastAPI)

Minimal API for local development with the Angular app.

HTTP endpoints are split across modules under [`routers/`](routers/) using FastAPI **`APIRouter`** (same general idea as multiple C# API controllers). [`main.py`](main.py) creates the app, configures middleware, and **`include_router()`** for each module.

### Persistence (SQLite + SQLModel)

- **ORM**: [SQLModel](https://sqlmodel.tiangolo.com/) (SQLAlchemy + Pydantic) — fits FastAPI well.
- **Database file**: `data/app.db` (created on first run). The file is **gitignored**; only your machine keeps the data.
- **Routes**: `GET/POST /api/items`, `DELETE /api/items/{id}` — see [`routers/items.py`](routers/items.py) and [`models/item.py`](models/item.py).

For production or team setups, consider hosted Postgres (Neon, Supabase, etc.) instead of SQLite; the router/service pattern stays the same, only the connection string and driver change.

### Portfolio-style images (disk + metadata)

- **Uploads**: `POST /api/portfolio` (multipart: `file` + optional `title` form field). Files go to `data/uploads/` with a random name; only JPEG, PNG, GIF, WebP up to **5 MB**.
- **List**: `GET /api/portfolio` returns JSON including `image_url` paths like `/media/{file}`.
- **Serving files**: FastAPI mounts **`StaticFiles`** at **`/media`**. With the Angular dev proxy, use the same `/media/...` URL in `<img src>` (see root `frontend/proxy.conf.json`).
- **Delete**: `DELETE /api/portfolio/{id}` removes the DB row and the file on disk.

For production, move uploads to object storage (S3, R2, etc.) and store **HTTPS URLs** in the database instead of local paths.

## Setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Editor analysis (Pylance/Pyright): create **`backend/.venv`** and install dependencies (above). Open the **monorepo root** in your editor so the root [`pyrightconfig.json`](../pyrightconfig.json) can use that venv; or set the Python interpreter to `backend/.venv/bin/python` manually.

## Run (hot reload)

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

- OpenAPI docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- Health: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

## Proxy from Angular

With `npm start` in `frontend/`, requests to `/api/...` are proxied to this server (see `frontend/proxy.conf.json`).

Example from the browser console after the app is running:

```js
fetch('/api/hello').then((r) => r.json()).then(console.log);
```
