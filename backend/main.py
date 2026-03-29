from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.staticfiles import StaticFiles

from database import UPLOAD_DIR, create_db_and_tables
from routers import hello as hello_router
from routers import items as items_router
from routers import portfolio as portfolio_router


@asynccontextmanager
async def lifespan(_app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title="Base template API", version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(hello_router.router)
app.include_router(items_router.router)
app.include_router(portfolio_router.router)

app.mount(
    "/media",
    StaticFiles(directory=str(UPLOAD_DIR.resolve())),
    name="media",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
