from duckduckgo_search import DDGS
import time

def web_search(query: str) -> str:
    try:
        time.sleep(2)
        with DDGS() as ddgs:
            results = list(ddgs.text(
                query,
                max_results=3,
                region='wt-wt',
                safesearch='off'
            ))
        
        if not results:
            # Try simpler query
            with DDGS() as ddgs:
                results = list(ddgs.text(
                    query.split()[0:3],
                    max_results=3
                ))
        
        if not results:
            return f"Search completed for '{query}' but no results returned. Try a simpler query."
        
        output = f"🔍 Search Results for: '{query}'\n\n"
        for i, r in enumerate(results, 1):
            output += f"{i}. **{r['title']}**\n"
            output += f"   {r['body'][:300]}\n\n"
        return output
    except Exception as e:
        return f"Search error: {str(e)}"