
from langchain_tavily import TavilySearch
web_search = TavilySearch(
        max_results=3,
        topic="general",
        search_depth="basic",
        )

#python -m pip install -U langchain-tavily
