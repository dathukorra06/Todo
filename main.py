from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Todo API")

# CORS settings (adjust port if your React runs on a different one)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5173",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Item(BaseModel):
    id: int | None = None
    name: str

# Preloaded sample data
items = [
    {"id": 1, "name": "Learn FastAPI"},
    {"id": 2, "name": "Build React frontend"},
    {"id": 3, "name": "Connect frontend to backend"},
]
next_id = 4

@app.get("/items")
def get_items():
    return items

@app.post("/items", status_code=201)
def add_item(item: Item):
    global next_id
    new_item = {"id": next_id, "name": item.name}
    items.append(new_item)
    next_id += 1
    return new_item

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    idx = next((i for i, it in enumerate(items) if it["id"] == item_id), None)
    if idx is None:
        raise HTTPException(status_code=404, detail="Item not found")
    items.pop(idx)
    return
