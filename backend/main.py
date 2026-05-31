from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, text
from sqlalchemy.orm import declarative_base, Session
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:pass@db:5432/mydb")

engine = create_engine(DATABASE_URL)
Base = declarative_base()


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, default="")


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Demo API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ItemCreate(BaseModel):
    name: str
    description: str = ""


class ItemOut(BaseModel):
    id: int
    name: str
    description: str

    class Config:
        from_attributes = True


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/items", response_model=list[ItemOut])
def list_items():
    with Session(engine) as session:
        return session.query(Item).all()


@app.post("/api/items", response_model=ItemOut, status_code=201)
def create_item(data: ItemCreate):
    with Session(engine) as session:
        item = Item(name=data.name, description=data.description)
        session.add(item)
        session.commit()
        session.refresh(item)
        return item


@app.delete("/api/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    with Session(engine) as session:
        item = session.get(Item, item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Not found")
        session.delete(item)
        session.commit()
