from agents.planner import planner_agent
from agents.research_agent import research_agent
from agents.math_agent import math_agent
from agents.finalizer import finalizer_agent
from agents.code_agent import code_agent
from dotenv import load_dotenv
import os


load_dotenv()

def run_system(query: str):
    plan = planner_agent(query)

    results = []

    for task in plan["tasks"]:
        agent_name = task.get("agent")
        inp = task.get("input","").strip()

        if not inp:
            continue

        if agent_name == "research":
            output = research_agent(inp)

        elif agent_name == "math":
            output = math_agent(inp)

        elif agent_name == "code":
            output = code_agent(inp)

        else:
            output = f"Unknown agent: {agent_name}"

        results.append(f"{agent_name.upper()} RESULT: {output}")

    combined = "\n".join(results)

    final_answer = finalizer_agent(combined)

    return final_answer



if __name__ == "__main__":
    while True:
        query = input("\nUser: ")
        if query.lower() in ["exit", "quit"]:
            break

        answer = run_system(query)
        print("\nAgent:", answer)