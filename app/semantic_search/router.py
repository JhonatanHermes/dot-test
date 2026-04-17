from fastapi import APIRouter

from . import schemas, service

router = APIRouter(prefix="/semantic-search", tags=["semantic-search"])


@router.post(
    "/",
    response_model=schemas.SearchResponse,
    summary="Executar busca semantica",
    description="Gera embeddings para a consulta, consulta o indice FAISS e retorna os documentos mais relevantes.",
)
def semantic_search(request: schemas.SearchRequest):
    search_service = service.SemanticSearchService()
    return search_service.search(request.query, request.top_k)
