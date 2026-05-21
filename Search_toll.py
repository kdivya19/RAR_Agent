from tavily import TavilyClient
from tenacity import retry, stop_after_attempt, wait_fixed
from config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)


@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def search_web(query: str):

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    results = []

    for item in response["results"]:
        content = f"""
Title: {item.get('title')}

Content:
{item.get('content')}

Source:
{item.get('url')}
"""
        results.append(content)

    return results