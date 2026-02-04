from fastapi import FastAPI, HTTPException, status
from typing import List, Optional
from datetime import datetime
from models import ItemCreate, ItemUpdate, Item

app = FastAPI(
    title="Items API",
    description="シンプルなCRUD API",
    version="1.0.0"
)

items_db: dict[int, dict] = {}
item_id_counter = 1


@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate) -> Item:
    global item_id_counter

    now = datetime.now().isoformat()
    new_item = {
        "id": item_id_counter,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "category": item.category,
        "created_at": now
    }
    items_db[item_id_counter] = new_item
    item_id_counter += 1

    return Item(**new_item)


@app.get("/items", response_model=List[Item])
async def list_items(skip: int=0,
                    limit: int=100,
                    category: Optional[str] = None
                    ) -> list[Item]:

    items = list(items_db.values())
    if category:
        items = [item for item in items if item["category"] == category]
    return [Item(**item) for item in items[skip:skip+limit]]


@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int) -> Item:
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    return Item(**items_db[item_id])

@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id:int, item: ItemUpdate) -> Item:
    """指定IDのアイテムを更新する"""
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    stored_item = items_db[item_id]
    update_data = item.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        stored_item[key] = value
    
    items_db[item_id] = stored_item
    return Item(**stored_item)


@app.delete("/items/{item_id}")
async def delete_item(item_id:int) -> dict:
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found."
        )
    
    del items_db[item_id]
    return {"message": "Item deleted successfully"}


@app.get("/items/search", response_model=List[Item])
async def search_items(q:str):
    q = q.lower()
    items = list(items_db.values())
    item_list = [Item(**item) for item in items if q in item["name"].lower()]
    return item_list