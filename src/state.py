from typing import TypedDict, Annotated, List
import operator

class AgentState(TypedDict):
    topic: str
    # Use operator.add to append new queries/notes to the existing lists
    queries: Annotated[List[str], operator.add]
    research_notes: Annotated[List[str], operator.add]
    report: str
    sources: Annotated[List[str], operator.add]
    iteration_count: int 