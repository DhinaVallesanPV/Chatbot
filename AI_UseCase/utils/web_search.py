from langchain_community.tools.tavily_search import TavilySearchResults
from config.config import TAVILY_API_KEY

def get_web_search_tool():
    try:
        return TavilySearchResults(api_key=TAVILY_API_KEY)
    except Exception as e:
        print(f"Error getting web search tool: {e}")
        return None