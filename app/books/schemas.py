from pydantic import BaseModel, ConfigDict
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
    model_config = ConfigDict(from_attributes=True)
