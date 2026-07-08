from schemas.planning import RouterDecision
from schemas.state import State
from src.config import llm
from langchain_core.messages import SystemMessage, HumanMessage
from prompts.router import ROUTER_SYSTEM


def router_node(state: State) -> dict:
    topic = state["topic"]
    decider = llm.with_structured_output(RouterDecision)
    decision = decider.invoke(
        [
            SystemMessage(
                content=ROUTER_SYSTEM
            ),
            HumanMessage(
                content=f"Topic: {topic}"
            ),
        ]
    )
    return {
        "need_research": decision.need_research,
        "mode": decision.mode,
        "queries": decision.queries,
    }
def route_next(state: State) -> str:
    return "research" if state["needs_research"] else "orchestrator"

