from core.speaker import speak

def on_app_open(app_name):
    speak(f"{app_name} has been opened successfully.")

def on_calculation_result(result):
    speak(f"The result is {result}")

def on_joke(joke):
    speak(joke)

def idle_reminder():
    speak("I am here if you need any help.")
