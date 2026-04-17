from fastapi import HTTPException
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

from app.core.config import settings

from .prompt_builder import get_python_chat_prompt


class ChatService:
    """
    Servico que orquestra a integracao com o modelo de linguagem (LLM).
    Utiliza LangChain para gerenciar o fluxo de mensagens e garantir que
    o modelo receba o contexto adequado.
    """

    def __init__(self):
        if not settings.OPENAI_API_KEY:
            self.model = None
        else:
            self.model = ChatOpenAI(
                api_key=settings.OPENAI_API_KEY,
                model=settings.OPENAI_MODEL,
                temperature=0.7,
            )
        self.prompt = get_python_chat_prompt()
        self.output_parser = StrOutputParser()

    async def get_response(self, message: str) -> str:
        """
        Executa a chain do LangChain no fluxo:
        Prompt Template -> LLM (OpenAI) -> String Parser.
        """
        if not self.model:
            return (
                "Mock Response: para criar uma lista em Python, use colchetes, "
                "por exemplo `frutas = ['maca', 'banana']`. "
                f"API Key nao configurada. Pergunta recebida: {message}"
            )

        try:
            chain = self.prompt | self.model | self.output_parser
            response = await chain.ainvoke({"input": message})
            return response
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc))
