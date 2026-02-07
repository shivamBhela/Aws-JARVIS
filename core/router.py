from skills.time import get_time
from skills.weather import get_weather
from skills.system import open_app
from skills.search import search_web
from skills.music import play_music
from skills.joke import tell_joke
from skills.system_info import get_system_info
from skills.calculator import calculate


def route_intent(intent, command):
    if intent == "time":
        return get_time()
    if intent == "weather":
        return get_weather()
    if intent == "system":
        return open_app(command)
    if intent == "search":
        return search_web(command)
    if intent == "music":
        return play_music(command)
    if intent == "joke":
        return tell_joke()
    if intent == "system_info":
        return get_system_info()
    if intent == "exit":
        return "Goodbye. Shutting down."
    if intent == "calculate":
        return calculate(command)

    return "Sorry, I don't understand that yet."
