from langgraph.graph import StateGraph, START, END
from schemas.state import State
from graph.orchestrator import orchestrator, fanout
from graph.worker import worker
from graph.reducer import reducer
import os
os.environ["LANGCHAIN_PROJECT"] = "blog-writing-agent"

graph = StateGraph(State)
graph.add_node("orchestrator", orchestrator)
graph.add_node("worker", worker)
graph.add_node("reducer", reducer)


graph.add_edge(START, "orchestrator")
graph.add_conditional_edges("orchestrator", fanout, ["worker"])
graph.add_edge("worker", "reducer")
graph.add_edge("reducer", END)

app = graph.compile()

out = app.invoke({"topic":"Write a blog on Self Attention", "sections": []})

print(out["final"])