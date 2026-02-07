def detect_intent(command):
    command = command.lower()

    if any(x in command for x in ["time", "clock"]):
        return "time"
    if any(x in command for x in ["weather", "temperature"]):
        return "weather"
    if any(x in command for x in ["open", "launch"]):
        return "system"
    if any(x in command for x in ["close", "exit", "stop"]):
        return "exit"
    if any(x in command for x in ["search", "google"]):
        return "search"
    if any(x in command for x in ["play", "music", "song"]):
        return "music"
    if any(x in command for x in ["joke", "funny"]):
        return "joke"
    if any(x in command for x in ["note", "remember"]):
        return "memory"
    if any(x in command for x in ["system", "cpu", "ram"]):
        return "system_info"
    if any(x in command for x in ["calculate", "plus", "minus", "into", "times", "x"]):
        return "calculate"
    if any(x in command for x in ["calculate", "+", "-", "*", "x", "into", "times", "/"]):
        return "calculate"


    return "unknown"
