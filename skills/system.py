import webbrowser
import os
import sys

# ==========================================================
# WEBSITE MAP (CENTRALIZED)
# ==========================================================

def open_website_with_urls(command):
    command = command.lower()

    website_map = {
        # Google ecosystem
        "gmail": "https://mail.google.com",
        "outlook": "https://outlook.live.com",
        "calendar": "https://calendar.google.com",
        "drive": "https://drive.google.com",
        "photos": "https://photos.google.com",
        "docs": "https://docs.google.com",
        "sheets": "https://sheets.google.com",
        "slides": "https://slides.google.com",
        "keep": "https://keep.google.com",
        "meet": "https://meet.google.com",
        "classroom": "https://classroom.google.com",

        # Dev & learning
        "github": "https://github.com",
        "gitlab": "https://gitlab.com",
        "stackoverflow": "https://stackoverflow.com",
        "leetcode": "https://leetcode.com",
        "hackerrank": "https://hackerrank.com",
        "replit": "https://replit.com",
        "codepen": "https://codepen.io",
        "freecodecamp": "https://freecodecamp.org",
        "w3schools": "https://w3schools.com",
        "mdn": "https://developer.mozilla.org",

        # Cloud
        "aws": "https://aws.amazon.com",
        "azure": "https://azure.microsoft.com",
        "google cloud": "https://cloud.google.com",
        "vercel": "https://vercel.com",
        "netlify": "https://netlify.com",

        # AI
        "chatgpt": "https://chat.openai.com",
        "openai": "https://openai.com",
        "huggingface": "https://huggingface.co",

        # Social
        "youtube": "https://youtube.com",
        "instagram": "https://instagram.com",
        "facebook": "https://facebook.com",
        "twitter": "https://twitter.com",
        "linkedin": "https://linkedin.com",
        "reddit": "https://reddit.com",

        # Entertainment
        "spotify": "https://open.spotify.com",
        "netflix": "https://netflix.com",
        "prime video": "https://primevideo.com",
        "disney": "https://disneyplus.com",

        # Utilities
        "maps": "https://maps.google.com",
        "translate": "https://translate.google.com",
        "weather": "https://weather.com",
        "news": "https://news.google.com",
    }

    for key, url in website_map.items():
        if key in command:
            webbrowser.open(url)
            return f"Opening {key}"

    return None


# ==========================================================
# MAIN SYSTEM SKILL
# ==========================================================

def open_app(command):
    command = command.lower()

    # ---------------- DESKTOP APPS ----------------

    try:
        if "chrome" in command:
            os.system("start chrome" if sys.platform == "win32" else "google-chrome")
            return "Opening Chrome"

        if "firefox" in command:
            os.system("start firefox" if sys.platform == "win32" else "firefox")
            return "Opening Firefox"

        if "edge" in command:
            os.system("start msedge" if sys.platform == "win32" else "microsoft-edge")
            return "Opening Microsoft Edge"

        if "calculator" in command or "calc" in command:
            os.system("calc" if sys.platform == "win32" else "gnome-calculator")
            return "Opening Calculator"

        if "notepad" in command:
            os.system("notepad" if sys.platform == "win32" else "gedit")
            return "Opening Notepad"

        if "cmd" in command or "command prompt" in command:
            os.system("start cmd" if sys.platform == "win32" else "gnome-terminal")
            return "Opening Command Prompt"

        if "powershell" in command:
            os.system("start powershell")
            return "Opening PowerShell"

        if "vscode" in command or "visual studio code" in command:
            os.system("code")
            return "Opening Visual Studio Code"

        if "task manager" in command:
            os.system("taskmgr" if sys.platform == "win32" else "gnome-system-monitor")
            return "Opening Task Manager"

        if "file explorer" in command or "explorer" in command:
            os.system("explorer" if sys.platform == "win32" else "nautilus")
            return "Opening File Explorer"

    except:
        pass

    # ---------------- WEBSITE MAP ----------------

    site_response = open_website_with_urls(command)
    if site_response:
        return site_response

    # ---------------- FALLBACK SEARCH ----------------

    search_terms = command.replace("open", "").strip()
    if search_terms:
        webbrowser.open(f"https://www.google.com/search?q={search_terms}")
        return f"I couldn't find an app. Searching Google for {search_terms}"

    return "Please tell me what you want to open."
