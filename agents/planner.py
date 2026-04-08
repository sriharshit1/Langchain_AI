from langchain_groq import ChatGroq
import json
import os
from config.loader import load_prompts

prompts = load_prompts()

def planner_agent(query: str) -> dict:

    llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    groq_api_key=os.getenv("GROQ_API_KEY"),
)
    prompt_template = prompts["planner"]
    prompt = prompt_template.format(query=query)

    response = llm.invoke(prompt).content
    # print("\n[RAW LLM OUTPUT]:", response)

    try:
        start = response.find("{")
        end = response.rfind("}") + 1
        json_str = response[start:end]

        return json.loads(json_str)
        
    except:
        return {"tasks": [{"agent": "research", "input": query}]}