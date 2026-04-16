from pydantic import BaseModel
from typing import List


class SearchRequest(BaseModel):
    query: str
    top_k: int = 3


class SearchResult(BaseModel):
    content: str
    score: float


class SearchResponse(BaseModel):
    query: str
    results: List[SearchResult]
