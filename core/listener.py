import speech_recognition as sr

recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.pause_threshold = 0.6
recognizer.phrase_threshold = 0.3
recognizer.dynamic_energy_threshold = True

mic = sr.Microphone()

def listen_command(timeout=3, phrase_limit=5):
    try:
        with mic as source:
            print("🎤 Listening...")
            audio = recognizer.listen(
                source,
                timeout=timeout,
                phrase_time_limit=phrase_limit
            )
        text = recognizer.recognize_google(audio)
        print("👂 Heard:", text)
        return text
    except sr.WaitTimeoutError:
        print("⏱️ Timeout")
        return None
    except sr.UnknownValueError:
        print("❌ Could not understand")
        return None
    except Exception as e:
        print("🔥 Mic error:", e)
        return None
