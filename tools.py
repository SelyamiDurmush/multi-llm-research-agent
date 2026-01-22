#Tools are things that the LLM/agent can use to complete a task that we can write ourself or import from langchain or other libraries.They can be used to get information from external sources, perform calculations, or interact with other

from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import Tool, BaseTool
from datetime import datetime

# DuckDuckGo Search Tool using Langchain's DuckDuckGoSearchRun to fetch current information from the web
search = DuckDuckGoSearchRun()
search_tool = Tool(
  name="DuckDuckGo_Search",
  func=search.run,
  description="Useful for when you need to look up current information on the web."
)

# Wikipedia Tool using Langchain's WikipediaAPIWrapper to fetch concise information from Wikipedia
api_wikipedia_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=100)
wikipedia_tool = WikipediaQueryRun(
    api_wrapper=api_wikipedia_wrapper,
    name="Wikipedia_Query",
    description="Useful for when you need to look up information on Wikipedia about a topic or person."
)