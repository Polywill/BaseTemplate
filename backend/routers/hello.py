from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["hello"])


@router.get("/hello")
def hello() -> dict[str, str]:
    return {"message": "Hello from FastAPI"}
