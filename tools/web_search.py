from duckduckgo_search import DDGS

def web_search(query: str, max_results: int = 3) -> str:
    """Search the web and return results"""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        
        if not results:
            return "No results found."
        
        output = f"🔍 Web Search Results for: '{query}'\n\n"
        for i, result in enumerate(results, 1):
            output += f"{i}. **{result['title']}**\n"
            output += f"   {result['body'][:200]}...\n"
            output += f"   Source: {result['href']}\n\n"
        
        return output
    except Exception as e:
        return f"Search error: {str(e)}"