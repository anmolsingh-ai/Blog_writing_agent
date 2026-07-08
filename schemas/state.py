from typing import Optional, TypedDict, List, Annotated
import operator
from schemas.planning import Plan, EvidenceItem

class State(TypedDict):
    topic: str
    mode: str
    needs_research: bool
    queries: List[str]
    evidence:List[EvidenceItem]
    plan: Optional[Plan]
    sections: Annotated[List[tuple[int,str]], operator.add]
    final: str
    