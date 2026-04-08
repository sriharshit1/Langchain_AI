from langchain_groq import ChatGroq
from config.loader import load_prompts
import os

prompts = load_prompts()


def finalizer_agent(context: str) -> str:

    llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    groq_api_key = os.getenv("GROQ_API_KEY"),
)
    prompt = prompts["finalizer"].format(context=context)
    response = llm.invoke(prompt)

    return response.content
