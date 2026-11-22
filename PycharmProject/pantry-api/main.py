from fastapi import FastAPI, HTTPException
from schemas import ItemCreate, ItemResponse
from database import init_db, add_item, get_all_items, delete_item
from services import get_expiring_items
from fastapi.responses import FileResponse

app = FastAPI(title="Pantry API")
init_db()

@app.get("/")
def read_index():
    return FileResponse("index.html")

@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(item: ItemCreate):
    return add_item(item)

@app.get("/items", response_model=list[ItemResponse])
def read_items():
    return get_all_items()

@app.get("/items/expiring", response_model=list[ItemResponse])
def read_expiring_items(days: int = 3):
    return get_expiring_items(days)

@app.delete("/items/{item_id}")
def remove_item(item_id: int):
    if not delete_item(item_id):
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message" : "Item deleted"}