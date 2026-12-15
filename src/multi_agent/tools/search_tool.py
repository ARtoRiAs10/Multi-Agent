"""Web search tool (DuckDuckGo, keyless) with a pure formatter for testing.

search_ddg(query, backend=None): backend is injectable for tests;
default lazily imports duckduckgo_search.DDGS (network call, errors -> "ERROR: ..." string
instead of raising into the agent loop).
"""


def format_results(rows) -> str:
    if not rows:
        return "No good search results found for that query."
    blocks = []
    for r in rows[:5]:
        blocks.append(f"Title: {r.get('title', 'N/A')}\nLink: {r.get('href', 'N/A')}\nSnippet: {r.get('body', 'N/A')}\n---")
    return "\n".join(blocks)


def _ddg_backend(query, max_results=5):
    from duckduckgo_search import DDGS

    with DDGS() as ddgs:
        return [r for r in ddgs.text(query, max_results=max_results)]


def search_ddg(query: str, backend=None) -> str:
    if not query or not query.strip():
        return "ERROR: empty search query"
    try:
        rows = (backend or _ddg_backend)(query)
    except Exception as e:  # noqa: BLE001 - search failures degrade to an ERROR string for the agent
        return f"ERROR: search failed: {e}"
    return format_results(rows)
