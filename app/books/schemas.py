from pydantic import BaseModel
from datetime import date
from typing import Optional


class BookBase(BaseModel):
    title: str
    author: str
    published_date: date
    summary: str


class BookCreate(BookBase):
    pass


class Book(BookBase):
    id: int

    class Config:
        from_attributes = True
