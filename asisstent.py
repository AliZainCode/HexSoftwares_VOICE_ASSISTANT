import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import os

# ---------- Text to Speech ----------
engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# ---------- Listen Function (NO PyAudio needed) ----------
def listen():
    fs = 44100
    seconds = 5

    print("Listening...")

    # IMPORTANT FIX: dtype='int16'
    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()

    write("temp.wav", fs, recording)

    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile("temp.wav") as source:
            audio = recognizer.record(source)

        command = recognizer.recognize_google(audio)
        print("You said:", command)

        os.remove("temp.wav")
        return command.lower()

    except:
        speak("Sorry, I did not understand.")
        return ""


# ---------- Greeting ----------
def greet():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")

    speak("I am your voice assistant. How can I help you?")


# ---------- Main Program ----------
if __name__ == "__main__":
    greet()

    while True:
        command = listen()

        if "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "time" in command:
            time = datetime.datetime.now().strftime("%H:%M")
            speak(f"The time is {time}")

        elif "wikipedia" in command:
            speak("Searching Wikipedia...")
            query = command.replace("wikipedia", "")
            try:
                result = wikipedia.summary(query, sentences=2)
                speak(result)
            except:
                speak("No result found")

        elif "exit" in command or "stop" in command:
            speak("Goodbye")
            break