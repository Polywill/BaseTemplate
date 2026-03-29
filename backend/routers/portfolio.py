from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from pydantic import BaseModel, Field
from sqlalchemy import func
from sqlmodel import Session, col, select

from database import UPLOAD_DIR, get_session
from models.portfolio_image import PortfolioImage

router = APIRouter(prefix="/api", tags=["portfolio"])

MAX_BYTES = 5 * 1024 * 1024  # 5 MiB
ALLOWED_TYPES: dict[str, str] = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/gif": ".gif",
    "image/webp": ".webp",
}


class PortfolioImageRead(BaseModel):
    id: int
    title: str = Field(default="")
    sort_order: int
    image_url: str


def _to_read(row: PortfolioImage) -> PortfolioImageRead:
    assert row.id is not None
    return PortfolioImageRead(
        id=row.id,
        title=row.title,
        sort_order=row.sort_order,
        image_url=f"/media/{row.file_name}",
    )


def _next_sort(session: Session) -> int:
    current = session.exec(select(func.max(PortfolioImage.sort_order))).first()
    return (current or 0) + 1


@router.get("/portfolio", response_model=list[PortfolioImageRead])
def list_portfolio(session: Session = Depends(get_session)) -> list[PortfolioImageRead]:
    statement = select(PortfolioImage).order_by(
        col(PortfolioImage.sort_order).asc(),
        col(PortfolioImage.id).asc(),
    )
    rows = list(session.exec(statement))
    return [_to_read(r) for r in rows]


@router.post("/portfolio", response_model=PortfolioImageRead)
async def upload_portfolio_image(
    session: Session = Depends(get_session),
    file: UploadFile = File(...),
    title: str = Form(default=""),
) -> PortfolioImageRead:
    content_type = (file.content_type or "").split(";")[0].strip().lower()
    if content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Only JPEG, PNG, GIF, or WebP images are allowed.",
        )

    data = await file.read()
    if len(data) > MAX_BYTES:
        raise HTTPException(status_code=413, detail="Image must be 5 MB or smaller.")

    ext = ALLOWED_TYPES[content_type]
    stored_name = f"{uuid4().hex}{ext}"
    dest = UPLOAD_DIR / stored_name
    dest.write_bytes(data)

    row = PortfolioImage(
        title=title.strip()[:200],
        file_name=stored_name,
        sort_order=_next_sort(session),
    )
    session.add(row)
    session.commit()
    session.refresh(row)
    return _to_read(row)


@router.delete("/portfolio/{image_id}", status_code=204)
def delete_portfolio_image(
    image_id: int,
    session: Session = Depends(get_session),
) -> None:
    row = session.get(PortfolioImage, image_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Image not found")

    path = UPLOAD_DIR / row.file_name
    if path.is_file():
        path.unlink()

    session.delete(row)
    session.commit()
