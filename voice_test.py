
import speech_recognition as sr

recognizer = sr.Recognizer()

print("JARVIS: Initializing microphone...")

try:
    with sr.Microphone() as source:
        print("JARVIS: Listening... Speak now!")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source, timeout=10)

    print("JARVIS: Processing your voice...")

    text = recognizer.recognize_google(audio)
    print("You said:", text)

except sr.WaitTimeoutError:
    print("JARVIS: No speech detected.")

except sr.UnknownValueError:
    print("JARVIS: Sorry, I couldn't understand.")

except sr.RequestError as e:
    print("JARVIS: Recognition service error:", e)

except Exception as e:
    print("JARVIS: Error:", e)
