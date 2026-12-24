
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(provider="ollama", model=None):
    if provider == "groq":
        selected_model = model or os.getenv("GROQ_LARGE_MODEL")

        return ChatGroq(
            model=selected_model,
            api_key=os.getenv("GROQ_API_KEY"),
            temperature=0
        )

    elif provider == "ollama":
        selected_model = model or os.getenv("OLLAMA_MODEL")

        return ChatOllama(
            model=selected_model,
            temperature=0
        )

    else:
        raise ValueError("Unsupported provider")


if __name__ == "__main__":
    llm = get_llm(provider="groq", model=os.getenv("GROQ_SMALL_MODEL"))

    response = llm.invoke("What is Generative AI? Explain simply.")

    print(response.content)
