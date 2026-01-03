import requests

HEADERS = {
    "User-Agent": "AgenticAI/1.0 (educational project)"
}

def web_search(query: str):
    try:
        # Step 1: Wikipedia search
        search_url = "https://en.wikipedia.org/w/api.php"
        search_params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "format": "json"
        }

        search_response = requests.get(
            search_url,
            params=search_params,
            headers=HEADERS,
            timeout=10
        )

        if search_response.status_code != 200:
            return "I could not find an answer on the web."

        search_data = search_response.json()

        results = search_data.get("query", {}).get("search", [])
        if not results:
            return "I could not find an answer on the web."

        page_title = results[0]["title"]

        # Step 2: Fetch summary
        summary_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{page_title}"
        summary_response = requests.get(
            summary_url,
            headers=HEADERS,
            timeout=10
        )

        if summary_response.status_code != 200:
            return "I could not find an answer on the web."

        summary_data = summary_response.json()
        return summary_data.get("extract", "No relevant information found.")

    except Exception:
        return "I could not find an answer on the web."
