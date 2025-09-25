# import json
# import os

# import requests
from crewai.tools import BaseTool
from duckduckgo_search import DDGS

# class SearchTools():

#   @tool("Search the internet")
#   def search_internet(query):
#     """Useful to search the internet
#     about a a given topic and return relevant results"""
#     top_result_to_return = 4
#     url = "https://google.serper.dev/search"
#     payload = json.dumps({"q": query})
#     headers = {
#         'X-API-KEY': os.environ['SERPER_API_KEY'],
#         'content-type': 'application/json'
#     }
#     response = requests.request("POST", url, headers=headers, data=payload)
#     # check if there is an organic key
#     if 'organic' not in response.json():
#       return """
# Sorry, I couldn't find anything about that, there could be an error with 
# your serper api key.
# """
#     else:
#       results = response.json()['organic']
#       string = []
#       for result in results[:top_result_to_return]:
#         try:
#           string.append('\n'.join([
#               f"Title: {result['title']}", f"Link: {result['link']}",
#               f"Snippet: {result['snippet']}", "\n-----------------"
#           ]))
#         except KeyError:
#           next

#       return '\n'.join(string)


class SearchTools(BaseTool):
    # def __init__(self):
    #     self.name: str = "Search the internet with DuckDuckGo"
    #     self.description: str = "Useful to search the internet" \
    #     " about a given topic and return relevant results."
    name :str= "Search the internet with DuckDuckGo"
    description :str= "Useful to search the internet about a given topic and " \
    "return relevant results."

    def _run(self, query: str):
        """Useful to search the internet
        about a given topic and return relevant results"""
        top_result_to_return = 4
        results = []

        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=top_result_to_return):
                try:
                    results.append(
                        "\n".join([
                            f"Title: {r.get('title')}",
                            f"Link: {r.get('href')}",
                            f"Snippet: {r.get('body')}",
                            "\n-----------------"
                        ])
                    )
                except Exception:
                    continue

        if not results:
            return "Sorry, I couldn't find anything about that."
        return "\n".join(results)