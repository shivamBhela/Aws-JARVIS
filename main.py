from core.wake_word import wait_for_wake_word_and_command
from core.intent_engine import detect_intent
from core.router import route_intent
from core.speaker import speak

def main():
    speak("Jarvis online. Say hey Jarvis followed by your command.")

    while True:
        command = wait_for_wake_word_and_command()

        if not command:
            speak("Yes?")
            continue

        print("User command:", command)

        intent = detect_intent(command)
        response = route_intent(intent, command)

        speak(response)

        if intent == "exit":
            break

if __name__ == "__main__":
    main()

