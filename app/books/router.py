from typing import List, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db

from . import schemas, service

router = APIRouter(prefix="/books", tags=["books"])


@router.post(
    "/",
    response_model=schemas.Book,
    summary="Cadastrar livro",
    description="Cria um novo livro na biblioteca virtual usando persistencia em SQLite.",
)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    book_service = service.BookService(db)
    return book_service.create_book(book)


@router.get(
    "/",
    response_model=List[schemas.Book],
    summary="Listar livros cadastrados",
    description="Retorna todos os livros persistidos no banco SQLite.",
)
def list_books(db: Session = Depends(get_db)):
    book_service = service.BookService(db)
    return book_service.list_books()


@router.get(
    "/search",
    response_model=List[schemas.Book],
    summary="Buscar livros por titulo ou autor",
    description="Permite consultar livros usando filtros parciais de titulo e/ou autor.",
)
def search_books(
    title: Optional[str] = Query(None, description="Trecho do titulo do livro."),
    author: Optional[str] = Query(None, description="Trecho do nome do autor."),
    db: Session = Depends(get_db),
):
    book_service = service.BookService(db)
    return book_service.search_books(title=title, author=author)
