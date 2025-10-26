# schemas.py
from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str

class BookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None

class BookOut(BaseModel):
    id: int
    title: str
    author: str

    class Config:
        orm_mode = True
