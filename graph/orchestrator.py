from schemas.planning import Plan
from schemas.state import State
from langgraph.types import Send
from langchain_core.messages import SystemMessage, HumanMessage
from src.config import llm
from prompts.orchestrator import ORCH_SYSTEM


def orchestrator(state: State) -> State:
    plan = llm.with_structured_output(Plan).invoke(
        [
            SystemMessage(
                content=(ORCH_SYSTEM )
            ),
            HumanMessage(content=f"Topic: {state['topic']}"),
        ]
    )
    return {"plan": plan}


def fanout(state: State):
    return [
        Send("worker", {"task": task, "topic": state["topic"], "plan": state["plan"]})
        for task in state["plan"].tasks
    ]

