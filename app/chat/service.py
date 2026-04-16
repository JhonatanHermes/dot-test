from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from app.core.config import settings
from .prompt_builder import get_python_chat_prompt
from fastapi import HTTPException


class ChatService:
    """
    Serviço que orquestra a integração com o modelo de linguagem (LLM).
    Utiliza LangChain para gerenciar o fluxo de mensagens e garantir que
    o modelo receba o contexto adequado (System Prompt).
    """

    def __init__(self):
        # Verifica a presença da chave de API para evitar falhas em tempo de execução
        if not settings.OPENAI_API_KEY:
            self.model = None
        else:
            self.model = ChatOpenAI(
                api_key=settings.OPENAI_API_KEY, model="gpt-4", temperature=0.7
            )
        self.prompt = get_python_chat_prompt()
        self.output_parser = StrOutputParser()

    async def get_response(self, message: str) -> str:
        """
        Executa a Chain do LangChain.
        O fluxo é: Prompt Template -> LLM (OpenAI) -> String Parser.
        """
        if not self.model:
            # Fallback seguro para quando a API Key não está disponível,
            # permitindo que o sistema continue rodando/sendo testado localmente.
            return f"Mock Response: Python é uma linguagem incrível! (API Key não configurada). Você perguntou: {message}"

        try:
            # A pipe syntax (|) do LangChain compõe os componentes em um fluxo executável
            chain = self.prompt | self.model | self.output_parser
            response = await chain.ainvoke({"input": message})
            return response
        except Exception as e:
            # Tratamento de erro centralizado para falhas na API externa
            raise HTTPException(status_code=500, detail=str(e))
