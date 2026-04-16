from sqlalchemy.orm import Session
from .repository import BookRepository
from .schemas import BookCreate


class BookService:
    def __init__(self, db: Session):
        self.repository = BookRepository(db)

    def list_books(self):
        return self.repository.get_books()

    def create_book(self, book_data: BookCreate):
        return self.repository.create_book(book_data)

    def search_books(self, title: str = None, author: str = None):
        return self.repository.search_books(title=title, author=author)
