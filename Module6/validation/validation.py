# curl -X POST http://127.0.0.1:8000/items -H "Content-Type: application/json" -d "{\"name\": \"Widget\", \"price\": 9.99}"
# curl -X POST http://127.0.0.1:8001/items -H "Content-Type: application/json" -d "{\"name\": \"Widget\", \"price\": \"abc\"}"

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float          # a number is required here


@app.post("/items")
async def create(item: Item):
    # This line only runs if validation passed
    return {"received": item}