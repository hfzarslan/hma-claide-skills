from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="FastAPI Basic Template")

# Pydantic model for request/response
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

# In-memory storage
items = {}
item_counter = 1

@app.get("/")
async def root():
    return {"message": "FastAPI is running!"}

@app.get("/items")
async def list_items():
    return {"items": list(items.values())}

@app.get("/items/{item_id}")
async def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]

@app.post("/items", status_code=201)
async def create_item(item: Item):
    global item_counter
    item_data = {"id": item_counter, **item.dict()}
    items[item_counter] = item_data
    item_counter += 1
    return item_data

@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    items[item_id] = {"id": item_id, **item.dict()}
    return items[item_id]

@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    del items[item_id]
    return {"message": "Item deleted"}
