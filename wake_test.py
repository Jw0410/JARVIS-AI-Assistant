
import speech_recognition as sr
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=5
        )

    return recognizer.recognize_google(audio).lower()

speak("Jarvis is now active. Call my name to wake me up.")

while True:
    try:
        print("\nWaiting for wake word: Jarvis...")

        voice = listen()
        print("Heard:", voice)

        if "jarvis" in voice:
            speak("Yes, sir. I am listening.")

            print("Ask your question...")

            question = listen()
            print("You asked:", question)

            speak("I heard you say " + question)

    except sr.WaitTimeoutError:
        continue

    except sr.UnknownValueError:
        continue

    except sr.RequestError:
        speak("Internet connection problem.")

    except KeyboardInterrupt:
        speak("Goodbye!")
        break
