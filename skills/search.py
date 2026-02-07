import webbrowser

def search_web(command):
    query = command.lower()
    for word in ["search", "google", "for"]:
        query = query.replace(word, "")
    query = query.strip()

    if not query:
        return "What should I search for?"

    webbrowser.open(f"https://www.google.com/search?q={query}")
    return f"Searching Google for {query}"
