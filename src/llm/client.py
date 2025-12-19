# src/llm/client.py
from langchain_openai import ChatOpenAI

_llm = None


def get_llm() -> ChatOpenAI:
    """
    Returns a singleton LLM instance.
    Initialized lazily on first access.
    """
    global _llm

    if _llm is None:
        _llm = ChatOpenAI(model="gpt-4.1", temperature=0)

    return _llm
