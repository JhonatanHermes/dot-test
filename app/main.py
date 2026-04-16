from fastapi import FastAPI
from app.core.database import engine, Base
from app.books.router import router as books_router
from app.chat.router import router as chat_router
from app.semantic_search.router import router as semantic_search_router

# Inicializa as tabelas do banco de dados na subida da aplicação
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library IA API",
    description="API para o desafio técnico: Livros, Chatbot IA e Busca Semântica.",
)


@app.get("/")
def read_root():
    return {"message": "Welcome to Library IA API. Check /docs for documentation."}


app.include_router(books_router)
app.include_router(chat_router)
app.include_router(semantic_search_router)
