from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, col, select

from database import get_session
from models.item import Item, ItemCreate, ItemRead

router = APIRouter(prefix="/api", tags=["items"])


@router.get("/items", response_model=list[ItemRead])
def list_items(session: Session = Depends(get_session)) -> list[Item]:
    statement = select(Item).order_by(col(Item.created_at).desc())
    return list(session.exec(statement))


@router.post("/items", response_model=ItemRead)
def create_item(
    payload: ItemCreate,
    session: Session = Depends(get_session),
) -> Item:
    item = Item.model_validate(payload)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.delete("/items/{item_id}", status_code=204)
def delete_item(
    item_id: int,
    session: Session = Depends(get_session),
) -> None:
    item = session.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    session.delete(item)
    session.commit()
