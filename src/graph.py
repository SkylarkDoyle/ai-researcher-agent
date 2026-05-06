from src.nodes import research_state, writer_node, reflect_node
from src.state import AgentState
from langgraph.graph import StateGraph, START, END

#  Initialize Graph
workflow = StateGraph(AgentState)

workflow.add_node("research", research_state)
workflow.add_node("writer", writer_node)

workflow.add_edge(START, "research")


def should_continue(state: AgentState):
    """
    Calls the reflection logic to decide the next step.
    """
    decision = reflect_node(state)
    return "more" if "more" in decision else "enough"


workflow.add_conditional_edges(
    "research", should_continue, {"more": "research", "enough": "writer"}
)

workflow.add_edge("writer", END)

# Compile
app = workflow.compile()
