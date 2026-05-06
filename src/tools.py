from dotenv import load_dotenv
from langchain_tavily import TavilySearch

load_dotenv()

def get_search_tool(max_results: int = 5):
    """
    Initializes and returns the Tavily search tool.
    """
    tool = TavilySearch(max_results=max_results)
    return tool