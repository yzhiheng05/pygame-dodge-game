from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/items", tags=["items"])


class Item(BaseModel):
    id: int
    name: str


ITEMS: dict[int, Item] = {}


@router.post("/")
def create_item(item: Item) -> Item:
    if item.id in ITEMS:
        raise HTTPException(status_code=409, detail="Item already exists")
    ITEMS[item.id] = item
    return item


@router.get("/{item_id}")
def get_item(item_id: int) -> Item:
    item = ITEMS.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
