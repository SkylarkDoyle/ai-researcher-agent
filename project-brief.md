# Project Brief: AI Researcher Agent

## Goal
An autonomous AI agent that researches topics via the web and generates structured Markdown reports with citations.

## Tech Stack
- **Orchestration:** LangGraph (Stateful, cyclic workflows)
- **LLM:** Groq (Llama 3 / Mixtral)
- **Search:** Tavily API
- **Language:** Python

## Core Workflow (The Graph)
1. **Input:** User provides a topic.
2. **Research:** Agent generates search queries and fetches content via Tavily.
3. **Reflect:** Agent evaluates gathered information.
   - If information is incomplete: Return to **Research** with new queries.
   - If information is sufficient: Proceed to **Write**.
4. **Write:** Compile information into a Markdown report with a "References" section.

## Constraints
- Must be "autonomous" (decides next steps).
- Must avoid repeating the same search.
- Must maintain memory of previous steps.
- Must stay within Groq free-tier rate limits.

## Success Criteria
- Runnable via `python main.py`.
- Produces a file or output containing a well-structured Markdown report.
- Includes verifiable citations.
