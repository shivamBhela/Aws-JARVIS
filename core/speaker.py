import pyttsx3
import queue
import threading

engine = pyttsx3.init()
engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)

voices = engine.getProperty("voices")
for v in voices:
    if "zira" in v.name.lower():
        engine.setProperty("voice", v.id)
        break

speech_queue = queue.Queue()

def voice_worker():
    while True:
        text = speech_queue.get()
        engine.say(text)
        engine.runAndWait()
        speech_queue.task_done()

threading.Thread(target=voice_worker, daemon=True).start()

def speak(text):
    print("JARVIS:", text)
    speech_queue.put(text)
