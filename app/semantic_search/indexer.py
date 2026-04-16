import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List


class SemanticIndexer:
    """
    Componente responsável por transformar texto em vetores (embeddings)
    e gerenciar o índice vetorial FAISS para buscas de similaridade.
    """

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        # Carrega o modelo de Transformer para gerar embeddings localmente (CPU)
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.documents = []

    def index_documents(self, docs: List[str]):
        """
        Processo de Indexação:
        1. Converte lista de strings em matriz de vetores (Embeddings).
        2. Inicializa o índice FAISS (IndexFlatL2 usa distância Euclidiana).
        3. Adiciona os vetores ao índice para busca posterior.
        """
        self.documents = docs
        embeddings = self.model.encode(docs)
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(embeddings).astype("float32"))

    def search(self, query: str, top_k: int = 3):
        """
        Processo de Busca:
        1. Transforma a query do usuário em um vetor.
        2. Busca no índice FAISS os 'top_k' vetores mais próximos.
        3. Retorna o conteúdo original e o score de distância.
        """
        if self.index is None:
            return []

        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(
            np.array(query_embedding).astype("float32"), top_k
        )

        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1:
                results.append(
                    {"content": self.documents[idx], "score": float(distances[0][i])}
                )
        return results

    def load_from_folder(self, folder_path: str):
        """
        Utilitário para carregar documentos de texto de um diretório,
        facilitando a expansão da base de conhecimento.
        """
        docs = []
        for filename in os.listdir(folder_path):
            if filename.endswith(".txt"):
                with open(
                    os.path.join(folder_path, filename), "r", encoding="utf-8"
                ) as f:
                    # Split by lines or just read all
                    content = f.read().split("\n")
                    docs.extend([line.strip() for line in content if line.strip()])
        self.index_documents(docs)


# Singleton instance for simplicity
indexer = SemanticIndexer()
