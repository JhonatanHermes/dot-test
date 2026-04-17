from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        description="Pergunta do usuario sobre programacao em Python.",
        examples=["Como criar uma lista em Python?"],
    )


class ChatResponse(BaseModel):
    response: str = Field(
        ...,
        description="Resposta gerada pelo modelo da OpenAI.",
        examples=[
            "Voce pode criar uma lista em Python usando colchetes, por exemplo: numeros = [1, 2, 3]."
        ],
    )
