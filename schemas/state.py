from typing import Optional, TypedDict, List, Annotated
import operator
from schemas.planning import Plan, EvidenceItem

class State(TypedDict):
    topic: str
    mode: str
    needs_research: bool
    queries: List[str]
    evidence: List[EvidenceItem]
    plan: Optional[Plan]

    as_of: str           # ISO date, e.g. "2026-01-29"
    recency_days: int    # 7 for weekly news, 30 for hybrid, etc.

    sections: Annotated[List[tuple[int,str]], operator.add]

    merged_md: str
    md_with_placeholders: str
    image_specs: List[dict]
    
    final: str
    