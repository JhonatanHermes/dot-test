from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from . import schemas, service

router = APIRouter(prefix="/books", tags=["books"])


@router.post("/", response_model=schemas.Book)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    book_service = service.BookService(db)
    return book_service.create_book(book)


@router.get("/", response_model=List[schemas.Book])
def list_books(db: Session = Depends(get_db)):
    book_service = service.BookService(db)
    return book_service.list_books()


@router.get("/search", response_model=List[schemas.Book])
def search_books(
    title: Optional[str] = Query(None),
    author: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    book_service = service.BookService(db)
    return book_service.search_books(title=title, author=author)
