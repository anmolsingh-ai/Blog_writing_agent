from langchain_tavily import TavilySearch
import os
from typing import List, Optional
from datetime import date

def _tavily_search(query: str, max_results: int = 5) -> List[dict]:
    if not os.getenv("TAVILY_API_KEY"):
        return []

    tool = TavilySearch(max_results=max_results)

    response = tool.invoke({"query": query})

    results = response.get("results", []) if isinstance(response, dict) else response

    normalized: List[dict] = []

    for r in results:
        normalized.append(
            {
                "title": r.get("title", ""),
                "url": r.get("url", ""),
                "snippet": r.get("content") or r.get("snippet", ""),
                "published_at": r.get("published_date") or r.get("published_at"),
                "source": r.get("source"),
            }
        )

    return normalized

def _iso_to_date(s: Optional[str]) -> Optional[date]:
    if not s:
        return None
    try:
        return date.fromisoformat(s[:10])
    except Exception:
        return None