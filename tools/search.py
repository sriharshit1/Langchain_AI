import os
from tavily import TavilyClient


def search(query: str) -> str:
    try:
        client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
        resposne = client.search(query = query,max_results=3)

        results =[]
        for r in resposne.get("results",[]):
            results.append(r.get("content",""))

        return f"\n".join(results) if results else "No results found."

    
    except Exception as e:
        return f"Search error: {e}"