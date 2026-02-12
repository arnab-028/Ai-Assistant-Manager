import requests
from .base_tool import BaseTool

class WebSearchTool(BaseTool):
    name = "web_search"
    description = "Search the web"

    def execute(self, query: str):
        response = requests.get(f"https://api.duckduckgo.com/?q={query}&format=json")
        return response.json().get("Abstract", "No result found")
