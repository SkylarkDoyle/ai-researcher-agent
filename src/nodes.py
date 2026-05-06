import os
from src.state import AgentState
from src.tools import get_search_tool
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model=os.getenv("GROQ_MODEL", ""))
search_tool = get_search_tool()


def research_state(state: AgentState):
    """
    Brainstorms queries and fetches information.
    """
    current_count = state.get("iteration_count", 0)
    prompt = f"Provide 3 search queries to research the topic: {state['topic']}. Separate them by newlines."
    response = model.invoke(prompt)
    queries = [q.strip() for q in response.content.split("\n") if q.strip()]
    search_results = []
    sources = []
    for q in queries:
        raw_results = search_tool.invoke({"query": q})
        search_results.extend([res["content"] for res in raw_results["results"]])
        sources.extend([res["url"] for res in raw_results["results"]])

    return {
        "queries": queries,
        "research_notes": search_results,
        "sources": sources,
        "iteration_count": current_count + 1,
    }


def reflect_node(state: AgentState):
    """
    Decides if we should keep researching or move to writing.
    """
    if state.get("iteration_count", 0) > 3:
        return "enough"

    summary_of_notes = "\n".join(state["research_notes"][-5:])
    prompt = f"Based on these notes: {summary_of_notes}\nDo we have enough to write a report on {state['topic']}? Reply only with 'enough' or 'more'"

    response = model.invoke(prompt)
    decision = response.content.strip().lower()

    return "enough" if "enough" in decision else "more"


def writer_node(state: AgentState):
    """
    Generates the final markdown report.
    """
    all_notes = "\n".join(state["research_notes"])
    all_sources = "\n".join(state["sources"])

    prompt = (
        f"Write a professional markdown report about {state['topic']}"
        f"\nbased on these notes:\n{all_notes}"
        f"\nInclude a 'Sources' {all_sources} at the end"
    )
    report = model.invoke(prompt)
    return {"report": report.content}
