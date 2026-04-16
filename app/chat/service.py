from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from app.core.config import settings
from .prompt_builder import get_python_chat_prompt
from fastapi import HTTPException


class ChatService:
    def __init__(self):
        if not settings.OPENAI_API_KEY:
            self.model = None
        else:
            self.model = ChatOpenAI(
                api_key=settings.OPENAI_API_KEY, model="gpt-4", temperature=0.7
            )
        self.prompt = get_python_chat_prompt()
        self.output_parser = StrOutputParser()

    async def get_response(self, message: str) -> str:
        if not self.model:
            # Mock behavior if API Key is missing for demonstration
            return f"Mock Response: Python é uma linguagem incrível! (API Key não configurada). Você perguntou: {message}"

        try:
            chain = self.prompt | self.model | self.output_parser
            response = await chain.ainvoke({"input": message})
            return response
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
