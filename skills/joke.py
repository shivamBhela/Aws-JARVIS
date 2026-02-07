import random

def tell_joke():
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "Why was the computer cold? It forgot to close its Windows.",
        "I tried to catch fog yesterday… Mist."
    ]
    return random.choice(jokes)
