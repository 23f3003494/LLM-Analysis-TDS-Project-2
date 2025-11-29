# app_prep_gemini.py
import json
from langgraph.graph import StateGraph, END
from state import AppState
from nodes.prep_agent import prep_agent_node
from nodes.execution_agent import execution_agent_node
from nodes.submit_agent import submit_agent_node

def build_app():
    graph = StateGraph(AppState)

    # Add nodes
    graph.add_node("prep_agent", prep_agent_node)
    graph.add_node("execution_agent", execution_agent_node)
    graph.add_node("submit_agent", submit_agent_node)

    # Entry point: start with prep
    graph.set_entry_point("prep_agent")

    # Flow: prep_agent -> execution_agent -> END
    graph.add_edge("prep_agent", "execution_agent")
    graph.add_edge("execution_agent", "submit_agent")
    graph.add_edge("submit_agent", END)

    return graph.compile()

# if __name__ == "__main__":
#     app = build_app()

#     # Fill these with your real test values:
#     initial: AppState = {
#         "url": "https://your-quiz-host/task-page",   # main quiz URL
#         "email": "23f3003494@ds.study.iitm.ac.in",
#         "secret": "your_secret_here",
#     }

#     final_state = app.invoke(initial)

#     print("\n=== PREPARED TASK DESCRIPTION ===")
#     print(final_state.get("prep_task_description"))

#     print("\n=== EXECUTION LOG ===")
#     for line in final_state.get("exec_log", []):
#         print(line)

#     print("\n=== FINAL ANSWER JSON ===")
#     print(final_state.get("final_answer"))