import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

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
            if (word.lower() == "victor"):
                speak("Ya")
                # Listen for command
                with sr.Microphone() as source:
                    print("Victor active")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)


        except Exception as e:
            print(f"Error: {e}")