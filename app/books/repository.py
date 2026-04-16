from sqlalchemy.orm import Session
from . import models, schemas


class BookRepository:
    """
    Repositório responsável pela abstração do acesso ao banco de dados SQLite.
    Centraliza as consultas SQLAlchemy para garantir que a lógica de persistência
    esteja separada da lógica de negócio.
    """

    def __init__(self, db: Session):
        self.db = db

    def get_books(self, skip: int = 0, limit: int = 100):
        # Retorna todos os livros com suporte a paginação simples
        return self.db.query(models.Book).offset(skip).limit(limit).all()

    def create_book(self, book: schemas.BookCreate):
        # Converte o schema Pydantic para modelo SQLAlchemy e persiste
        db_book = models.Book(**book.model_dump())
        self.db.add(db_book)
        self.db.commit()
        self.db.refresh(db_book)
        return db_book

    def search_books(self, title: str = None, author: str = None):
        """
        Realiza busca filtrada. O uso de '.contains()' gera um SQL 'LIKE %text%',
        permitindo buscas parciais e flexíveis por título ou autor.
        """
        query = self.db.query(models.Book)
        if title:
            query = query.filter(models.Book.title.contains(title))
        if author:
            query = query.filter(models.Book.author.contains(author))
        return query.all()
