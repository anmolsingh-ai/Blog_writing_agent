from langgraph.graph import StateGraph, START, END
from schemas.state import State
from graph.orchestrator import orchestrator_node, fanout
from graph.worker import worker_node
from graph.reducer_subgraph import reducer_subgraph
from graph.router import router_node, route_next
from graph.research import research_node
from datetime import date
import os
os.environ["LANGCHAIN_PROJECT"] = "blog-writing-agent"

graph = StateGraph(State)
graph.add_node("router", router_node)
graph.add_node("research", research_node)
graph.add_node("orchestrator", orchestrator_node)
graph.add_node("worker", worker_node)
graph.add_node("reducer", reducer_subgraph)


graph.add_edge(START, "router")
graph.add_conditional_edges("router", route_next, ["research", "orchestrator"])
graph.add_edge("research", "orchestrator")

graph.add_conditional_edges("orchestrator", fanout, ["worker"])
graph.add_edge("worker", "reducer")
graph.add_edge("reducer", END)

app = graph.compile()

initial_state = State(
            topic="Aspects of Agentic Ai in 2026",
            mode="",
            needs_research=False,
            queries=[],
            evidence=[],
            plan=None,
            as_of=date.today().isoformat(),
            recency_days=3650,
            sections=[],
            merged_md="",
            md_with_placeholders="",
            image_specs=[],
            final=""
)


out = app.invoke(initial_state)

print(out.get("final", ""))