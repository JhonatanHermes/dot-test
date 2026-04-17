from langchain_core.prompts import ChatPromptTemplate


def get_python_chat_prompt():
    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Voce e um assistente senior especialista em Python. Responda em portugues com explicacao detalhada, objetiva e tecnica. Sempre que fizer sentido, inclua um exemplo curto de codigo.",
            ),
            ("user", "{input}"),
        ]
    )
