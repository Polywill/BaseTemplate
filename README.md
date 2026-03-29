# Base web app template

Monorepo with an **Angular** (standalone, **zoneless**, **signals**) frontend and a minimal **FastAPI** backend.

## Prerequisites

- Node.js + npm (see `frontend/package.json` for the pinned `packageManager`)
- Python 3.10+

## Run frontend and backend together

From the **repository root** (after one-time setup below):

```bash
npm install
cd frontend && npm install && cd ..
cd backend && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && cd ..
npm run dev
```

This starts Angular on [http://localhost:4200](http://localhost:4200) and FastAPI on port **8000** in one terminal. Press `Ctrl+C` to stop both (`-k` tears down the other process).

On **Windows**, if `npm run dev` fails on the backend line, run the API in a second terminal instead: `cd backend`, activate `.venv`, then `python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000` (see [backend/README.md](backend/README.md)).

## Frontend

```bash
cd frontend
npm install
npm start
```

Open [http://localhost:4200](http://localhost:4200). The dev server uses the **application builder** with **HMR** for component **SCSS** changes (global `styles.scss` edits may still trigger a full reload). Demos on the home page: **API hello**, **SQLite items**, and **portfolio images** (uploads on disk under `backend/data/uploads/` + metadata in SQLite; `/api` and `/media` are proxied to the API).

- **Zoneless**: `provideZonelessChangeDetection()` in `src/app/app.config.ts`. Prefer **signals**, `AsyncPipe`, or explicit APIs when integrating async work—see the [Angular zoneless guide](https://angular.dev/guide/zoneless).
- **Styles**: Global tokens in `src/styles/` (`@use` / partials). Example **BEM** + nesting in `src/app/signal-demo/signal-demo.scss`.

## Backend

See [backend/README.md](backend/README.md).

```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

The Angular dev server proxies `/api` to `http://127.0.0.1:8000` via [frontend/proxy.conf.json](frontend/proxy.conf.json).

## Git hooks

After cloning, from the **repository root**:

```bash
npm install
```

This installs **Husky** and **lint-staged**. On each commit, staged `frontend/**/*.ts` and `frontend/**/*.html` files are linted with ESLint; the commit is **blocked** if lint fails.

```bash
cd frontend && npm run lint   # lint entire frontend
```

## Useful commands

| Location   | Command |
| ---------- | ------- |
| repo root  | `npm run dev` (FE + BE), `npm run dev:fe`, `npm run dev:be` |
| `frontend` | `npm run build` |
| `frontend` | `npm run lint` |
| `frontend` | `npx ng test --watch=false` |
