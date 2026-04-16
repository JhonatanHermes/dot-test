# Library IA Project

Este projeto é uma API completa desenvolvida com FastAPI que integra funcionalidades de biblioteca virtual, chatbot de IA e busca semântica.

## Funcionalidades
1.  **Books API**: CRUD completo de livros com persistência em SQLite.
2.  **Chatbot IA**: Interface com GPT-4 via LangChain para responder dúvidas sobre Python.
3.  **Busca Semântica**: Busca de similaridade em documentos usando SentenceTransformers e FAISS.

## Tecnologias Utilizadas
- **FastAPI**: Framework web.
- **SQLAlchemy & SQLite**: Banco de dados e ORM.
- **Pydantic**: Validação de dados.
- **LangChain & OpenAI**: Orquestração de LLM.
- **SentenceTransformers**: Gerador de Embeddings local.
- **FAISS**: Vector Store para busca eficiente.
- **Pytest**: Suite de testes.

## Instalação

1.  Clone o repositório.
2.  Crie um ambiente virtual:
    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows: venv\Scripts\activate
    ```
3.  Instale as dependências:
    ```bash
    pip install -r requirements.txt
    ```
4.  Configure as variáveis de ambiente no arquivo `.env` (use o `.env.example` como base):
    ```env
    OPENAI_API_KEY=sua_chave_aqui
    DATABASE_URL=sqlite:///./sql_app.db
    ```

## Execução

Para rodar a aplicação:
```bash
uvicorn app.main:app --reload
```
Acesse a documentação interativa em: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Testes

Para executar os testes unitários e integrados:
```bash
pytest
```

## Exemplos de Uso (Endpoints)

### 1. Criar um Livro
**POST** `/books/`
```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "published_date": "2008-08-01",
  "summary": "Um guia sobre boas práticas de programação."
}
```

### 2. Chatbot Python
**POST** `/chat/`
```json
{
  "message": "Como criar uma lista em Python?"
}
```

### 3. Busca Semântica
**POST** `/semantic-search/`
```json
{
  "query": "Quem criou a linguagem Python?",
  "top_k": 2
}
```

## Estrutura do Projeto
- `app/books`: Lógica da biblioteca virtual.
- `app/chat`: Integração com LangChain/OpenAI.
- `app/semantic_search`: Motor de busca vetorial.
- `app/core`: Configurações globais e banco de dados.
- `app/tests`: Suite de testes automatizados.
