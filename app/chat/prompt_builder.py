from langchain_core.prompts import ChatPromptTemplate


def get_python_chat_prompt():
    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Você é um assistente sênior especialista em Python. Responda de forma clara, objetiva e técnica.",
            ),
            ("user", "{input}"),
        ]
    )
