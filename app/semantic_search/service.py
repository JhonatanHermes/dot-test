from .indexer import indexer
from .schemas import SearchResponse, SearchResult
import os


class SemanticSearchService:
    def __init__(self):
        self.indexer = indexer
        # Initialize index if empty
        if not self.indexer.documents:
            doc_path = os.path.join(os.path.dirname(__file__), "documents")
            self.indexer.load_from_folder(doc_path)

    def search(self, query: str, top_k: int = 3) -> SearchResponse:
        results_data = self.indexer.search(query, top_k)
        results = [SearchResult(**res) for res in results_data]
        return SearchResponse(query=query, results=results)
