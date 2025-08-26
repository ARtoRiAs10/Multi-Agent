from duckduckgo_search import DDGS

def search_ddg(query: str):
    """
    A custom search tool that uses the DuckDuckGo Search library to perform
    a web search without needing an API key.

    This function takes a search query, performs the search, and processes
    the results to return a clean, formatted string containing the top search
    results. This formatted string is designed to be easily understood by an LLM.

    Args:
        query (str): The search query to look up.

    Returns:
        str: A formatted string of the top 5 search results, or an error message.
    """
    try:
        # The DDGS() context manager handles session management.
        with DDGS() as ddgs:
            # ddgs.text() returns a generator of search results.
            # We'll fetch the top 5 results.
            search_results = [r for r in ddgs.text(query, max_results=5)]

        if not search_results:
            return "No good search results found for that query."

        # Process and format the results for the LLM
        processed_results = []
        for result in search_results:
            # The keys in the result dictionary are 'title', 'href', and 'body'
            processed_results.append(
                f"Title: {result.get('title', 'N/A')}\n"
                f"Link: {result.get('href', 'N/A')}\n"
                f"Snippet: {result.get('body', 'N/A')}\n"
                "---"  # Separator for readability
            )
        
        return "\n".join(processed_results)

    except Exception as e:
        return f"An unexpected error occurred while searching: {e}"

# Example of how to test this function directly (optional)
if __name__ == '__main__':
    # This block will only run if you execute this file directly
    test_query = "What are the key features of CrewAI?"
    print(f"--- Testing search tool with query: '{test_query}' ---")
    results = search_ddg(test_query)
    print(results)