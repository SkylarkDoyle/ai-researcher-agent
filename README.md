# AI Researcher Agent 🤖🔍

An autonomous AI agent built with **LangGraph**, **Groq**, and **Tavily** that researches topics on the web and generates comprehensive Markdown reports with citations.

## 🌟 Features
- **Autonomous Loops**: The agent decides which search queries to run and when it has enough information.
- **Reflection Step**: A dedicated evaluation node that checks research quality before writing.
- **Blazing Fast**: Powered by Groq's Llama 3 models for near-instant inference.
- **Citations Included**: Automatically tracks sources and appends them to the final report.
- **Interactive CLI**: Real-time progress updates and a sleek ASCII interface.

## 🛠️ Tech Stack
- **Orchestration**: LangGraph
- **LLM**: Groq (Llama 3 70B)
- **Search API**: Tavily
- **Environment**: Python 3.10+

## 🎓 What You Will Learn

- **Integrating Search APIs**: Using LangChain community tools to orchestrate real-time web research via the Tavily API.
- **State Management & Type Safety**: Implementing custom `TypedDict` schemas and utilizing `Annotated` reducers to append data to shared memory without overwriting.
- **Cyclic Agentic Workflows**: Architecting complex agent behaviors using LangGraph to manage sequential nodes and conditional routing logic.
- **Native File Handling**: Saving and updating research reports dynamically as Markdown files using standard Python file I/O.
- **Interactive CLI Design**: Building a robust terminal interface with ASCII art and persistent input loops for a premium user experience.
- **Real-time State Streaming**: Leveraging LangGraph's streaming capabilities to provide instant feedback on the agent's internal progress and thought process.

## 🚀 Getting Started


### 1. Clone the repository
```bash
git clone <your-repo-url>
cd ai-researcher-agent
```

### 2. Set up Environment
Create a `.env` file in the root directory:
```env
TAVILY_API_KEY=your_tavily_key
GROQ_API_KEY=your_groq_key
GROQ_MODEL=llama-3.3-70b-versatile
```

### 3. Install Dependencies
```bash
python -m venv venv
source venv/bin/scripts/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Run the Agent
```bash
python main.py
```

## 🧠 How it Works
1. **Research Node**: Brainstorms search queries and fetches data via Tavily.
2. **Reflection Edge**: Evaluates the gathered notes. If info is missing, it loops back to Research.
3. **Writer Node**: Compiles all notes and sources into a structured Markdown file.

