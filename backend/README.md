# Backend (FastAPI)

Minimal API for local development with the Angular app.

HTTP endpoints are split across modules under [`routers/`](routers/) using FastAPI **`APIRouter`** (same general idea as multiple C# API controllers). [`main.py`](main.py) creates the app, configures middleware, and **`include_router()`** for each module.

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
