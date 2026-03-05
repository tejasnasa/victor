import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary

recognizer = sr.Recognizer()
engine = pyttsx3.init()

firefox_path = "C:/Program Files/Mozilla Firefox/firefox.exe"

webbrowser.register("firefox", None, webbrowser.BackgroundBrowser(firefox_path))

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://www.google.com")
    elif "open twitter" in c.lower():
        webbrowser.open("https://www.x.com")
    elif "open youtube" in c.lower():
        webbrowser.open("youtube.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        webbrowser.open(musicLibrary.music[song])

if __name__ == "__main__":
    speak("Hello sir!")

    while True:
		# listen to the wake word "Victor"
		# Obtain audio from the microphone
        r = sr.Recognizer()

        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if ("victor" in word.lower()):
                speak("Yes")
                # Listen for command
                with sr.Microphone() as source:
                    print("VICTOR ACTIVATED")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)


        except Exception as e:
            print(f"Error: {e}")