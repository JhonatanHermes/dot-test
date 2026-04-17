from typing import List

from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    query: str = Field(
        ...,
        description="Texto usado para buscar documentos semanticamente similares.",
        examples=["Quem criou a linguagem Python?"],
    )
    top_k: int = Field(
        3,
        description="Quantidade maxima de resultados retornados.",
        examples=[3],
    )


class SearchResult(BaseModel):
    content: str = Field(
        ...,
        description="Trecho do documento recuperado pela busca semantica.",
    )
    score: float = Field(
        ...,
        description="Distancia vetorial calculada pelo FAISS. Quanto menor, mais similar.",
    )


class SearchResponse(BaseModel):
    query: str = Field(..., description="Consulta original enviada pelo usuario.")
    results: List[SearchResult] = Field(
        ...,
        description="Resultados ordenados por similaridade semantica.",
    )
