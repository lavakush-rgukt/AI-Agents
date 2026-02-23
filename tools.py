import uuid # Essential for v1.0 tool-calling stability
from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

# Initialize search tools
# Use direct instances; they are already valid 'BaseTool' objects
web_search = DuckDuckGoSearchRun(name="web_search")
wiki_search = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper(), name="wiki_search")

# Final list to import into main.py
tools = [web_search, wiki_search]
