from fastapi import FastAPI

from app.books.router import router as books_router
from app.chat.router import router as chat_router
from app.core.database import Base, engine
from app.semantic_search.router import router as semantic_search_router

# Inicializa as tabelas do banco de dados na subida da aplicacao.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library IA API",
    description=(
        "API desenvolvida para a prova de backend com foco em IA. "
        "Inclui cadastro e consulta de livros em SQLite, chatbot com "
        "LangChain/OpenAI para perguntas sobre Python e busca semantica "
        "com embeddings e FAISS."
    ),
)


@app.get("/")
def read_root():
    return {"message": "Welcome to Library IA API. Check /docs for documentation."}


app.include_router(books_router)
app.include_router(chat_router)
app.include_router(semantic_search_router)
