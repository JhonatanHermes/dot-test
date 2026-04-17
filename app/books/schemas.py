from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class BookBase(BaseModel):
    title: str = Field(
        ...,
        description="Titulo do livro.",
        examples=["Clean Code"],
    )
    author: str = Field(
        ...,
        description="Autor principal da obra.",
        examples=["Robert C. Martin"],
    )
    published_date: date = Field(
        ...,
        description="Data de publicacao do livro.",
        examples=["2008-08-01"],
    )
    summary: str = Field(
        ...,
        description="Resumo curto do conteudo do livro.",
        examples=["Um guia sobre boas praticas de programacao."],
    )


class BookCreate(BookBase):
    pass


class Book(BookBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
