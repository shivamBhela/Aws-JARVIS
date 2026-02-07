from core.listener import listen_command

WAKE_WORDS = ["jarvis", "hey jarvis", "ok jarvis", "hello jarvis"
              "wake up jarvis", "wake jarvis", "hi jarvis"
              "jarvis wake up", "jarvis wake", "jarvis hi"]

def wait_for_wake_word_and_command():
    while True:
        text = listen_command(timeout=3, phrase_limit=6)
        if not text:
            continue

        text = text.lower()

        for w in WAKE_WORDS:
            if w in text:
                print("✅ Wake word detected")
                # remove wake word and return remaining command
                command = text.replace(w, "").strip()
                return command