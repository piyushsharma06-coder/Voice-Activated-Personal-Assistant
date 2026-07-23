import speech_recognition as sr
import pyttsx3

# Initialize Text-to-Speech
engine = pyttsx3.init()

# Set voice speed
engine.setProperty("rate", 170)

# Set volume
engine.setProperty("volume", 1.0)

# -------------------------
# Speak Function
# -------------------------
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# -------------------------
# Listen Function
# -------------------------
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\nListening...")
        speak("I'm listening.")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(source, timeout=5)

            print("Recognizing...")

            command = recognizer.recognize_google(audio)

            print("You:", command)

            return command.lower()

        except sr.WaitTimeoutError:
            speak("No speech detected.")
            return ""

        except sr.UnknownValueError:
            speak("Sorry, I could not understand.")
            return ""

        except sr.RequestError:
            speak("Internet connection is required.")
            return ""


# -------------------------
# Test
# -------------------------
if __name__ == "__main__":
    speak("Hello Piyush. I am your personal assistant.")

    text = listen()

    if text:
        speak("You said " + text)