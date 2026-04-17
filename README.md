# Library IA Project

Projeto desenvolvido em FastAPI para a prova de backend com foco em IA. Ele cobre as tres frentes pedidas no enunciado:

1. Cadastro e consulta de livros em uma biblioteca virtual.
2. Chatbot com LangChain e OpenAI para responder perguntas sobre Python.
3. Busca semantica de documentos com embeddings e FAISS.

## Funcionalidades

### 1. Books API
- Cadastro de livros com `title`, `author`, `published_date` e `summary`.
- Consulta de livros cadastrados.
- Busca por titulo e/ou autor com filtro parcial.
- Persistencia em SQLite com SQLAlchemy.

### 2. Chatbot IA
- Endpoint que recebe perguntas em texto sobre Python.
- Integracao com LangChain para compor prompt, modelo e parser de saida.
- Uso de modelo OpenAI configuravel por variavel de ambiente.
- Fallback mock para execucao local sem chave, preservando demonstracao e testes basicos.

### 3. Busca Semantica
- Carregamento de documentos `.txt` em `app/semantic_search/documents`.
- Geracao de embeddings com `SentenceTransformer`.
- Indexacao em memoria com FAISS.
- Retorno dos documentos mais relevantes por similaridade semantica.

## Tecnologias Utilizadas
- FastAPI
- SQLAlchemy + SQLite
- Pydantic
- LangChain + OpenAI
- SentenceTransformers
- FAISS
- Pytest

## Instalacao

1. Crie um ambiente virtual:
```bash
python -m venv venv
```

2. Ative o ambiente:
```bash
venv\Scripts\activate
```

3. Instale as dependencias:
```bash
pip install -r requirements.txt
```

4. Configure o arquivo `.env` com base no `.env.example`:
```env
OPENAI_API_KEY=sua_chave_aqui
OPENAI_MODEL=gpt-4
DATABASE_URL=sqlite:///./sql_app.db
```

## Execucao

```bash
uvicorn app.main:app --reload
```

Documentacao interativa: `http://127.0.0.1:8000/docs`

## Testes

```bash
pytest
```

## Exemplos de Uso

### 1. Cadastro de livro
**POST** `/books/`

```json
{
  "title": "Clean Code",
  "author": "Robert C. Martin",
  "published_date": "2008-08-01",
  "summary": "Um guia sobre boas praticas de programacao."
}
```

### 2. Consulta por titulo ou autor
**GET** `/books/search?title=Python`

**GET** `/books/search?author=Martin`

### 3. Chatbot sobre Python
**POST** `/chat/`

```json
{
  "message": "Como criar uma lista em Python?"
}
```

Exemplo de resposta:

```json
{
  "response": "Voce pode criar uma lista em Python usando colchetes, por exemplo: numeros = [1, 2, 3]. Listas sao estruturas mutaveis e aceitam diferentes tipos de dados."
}
```

### 4. Busca semantica
**POST** `/semantic-search/`

```json
{
  "query": "Quem criou a linguagem Python?",
  "top_k": 2
}
```

Exemplo de resposta:

```json
{
  "query": "Quem criou a linguagem Python?",
  "results": [
    {
      "content": "Foi criada por Guido van Rossum e lancada em 1991.",
      "score": 0.42
    }
  ]
}
```

## Como a busca semantica funciona

1. Os arquivos `.txt` da pasta `app/semantic_search/documents` sao lidos e divididos em trechos.
2. Cada trecho passa pelo modelo `all-MiniLM-L6-v2` para gerar embeddings.
3. Os vetores sao armazenados em um indice FAISS em memoria.
4. Quando chega uma consulta, ela tambem e convertida em embedding.
5. O FAISS compara a consulta com os vetores indexados e retorna os trechos mais proximos.

## Estrutura do Projeto
- `app/books`: rotas, schemas, servico e repositorio da biblioteca virtual.
- `app/chat`: endpoint, prompt e integracao com LangChain/OpenAI.
- `app/semantic_search`: indexacao vetorial, schemas e busca semantica.
- `app/core`: configuracoes globais e conexao com banco.
- `app/tests`: testes automatizados dos endpoints.
