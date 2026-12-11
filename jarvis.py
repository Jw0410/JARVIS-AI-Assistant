
import pyttsx3

engine = pyttsx3.init()

engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

speak("Hello! I am Jarvis. Your personal AI assistant.")
speak("I am ready to help you.")

