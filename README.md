# Base web app template

Monorepo with an **Angular** (standalone, **zoneless**, **signals**) frontend and a minimal **FastAPI** backend.

## Prerequisites

- Node.js + npm (see `frontend/package.json` for the pinned `packageManager`)
- Python 3.10+

## Frontend

```bash
cd frontend
npm install
npm start
```

Open [http://localhost:4200](http://localhost:4200). The dev server uses the **application builder** with **HMR** for component **SCSS** changes (global `styles.scss` edits may still trigger a full reload).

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
| `frontend` | `npm run build` |
| `frontend` | `npm run lint` |
| `frontend` | `npx ng test --watch=false` |
