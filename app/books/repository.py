from sqlalchemy.orm import Session
from . import models, schemas


class BookRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_books(self, skip: int = 0, limit: int = 100):
        return self.db.query(models.Book).offset(skip).limit(limit).all()

    def create_book(self, book: schemas.BookCreate):
        db_book = models.Book(**book.model_dump())
        self.db.add(db_book)
        self.db.commit()
        self.db.refresh(db_book)
        return db_book

    def search_books(self, title: str = None, author: str = None):
        query = self.db.query(models.Book)
        if title:
            query = query.filter(models.Book.title.contains(title))
        if author:
            query = query.filter(models.Book.author.contains(author))
        return query.all()
