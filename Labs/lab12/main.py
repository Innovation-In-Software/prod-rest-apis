from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Donis Greatest Lab")

@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return {"result": a + b}

@app.get("/subtract/{a}/{b}")
def plus(a: int, b: int):
    return {"result": a - b}
