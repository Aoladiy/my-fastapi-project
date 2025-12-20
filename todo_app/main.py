import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import TodoItem
from schemas import TodoCreate, TodoUpdate, TodoOut

APP_DATA_DIR = os.getenv("DATA_DIR", "/app/data")


@asynccontextmanager
async def lifespan(app: FastAPI):
    os.makedirs(APP_DATA_DIR, exist_ok=True)
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="TODO Service",
    lifespan=lifespan,
)


@app.post("/items", response_model=TodoOut, status_code=status.HTTP_201_CREATED)
def create_item(payload: TodoCreate, db: Session = Depends(get_db)):
    item = TodoItem(
        title=payload.title,
        description=payload.description,
        completed=payload.completed,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@app.get("/items", response_model=list[TodoOut])
def list_items(db: Session = Depends(get_db)):
    return db.query(TodoItem).order_by(TodoItem.id.asc()).all()


@app.get("/items/{item_id}", response_model=TodoOut)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(TodoItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.put("/items/{item_id}", response_model=TodoOut)
def update_item(item_id: int, payload: TodoUpdate, db: Session = Depends(get_db)):
    item = db.get(TodoItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    if payload.title is not None:
        item.title = payload.title
    if payload.description is not None:
        item.description = payload.description
    if payload.completed is not None:
        item.completed = payload.completed

    db.commit()
    db.refresh(item)
    return item


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(TodoItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(item)
    db.commit()
    return None
