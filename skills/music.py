import webbrowser

def play_music(command):
    song = command.replace("play", "").replace("music", "").strip()
    if not song:
        webbrowser.open("https://youtube.com")
        return "Playing music on YouTube"
    webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
    return f"Playing {song} on YouTube"
