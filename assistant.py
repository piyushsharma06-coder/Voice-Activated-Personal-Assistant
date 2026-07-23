from speech import speak, listen
from datetime import datetime
from weather import get_weather
from news import get_news
from reminder import add_reminder, show_reminders


# ==========================================
# Greeting Function
# ==========================================
def greet():
    """
    Greets the user according to the current time.
    """

    hour = datetime.now().hour

    if hour < 12:
        speak("Good Morning, Piyush! I hope you're having a wonderful morning.")

    elif hour < 18:
        speak("Good Afternoon, Piyush! I hope your day is going well.")

    else:
        speak("Good Evening, Piyush! I hope you had a great day.")

    speak("Hello! My name is Shivans.")
    speak("I am your personal voice assistant.")
    speak("I'm always here to help you.")
    speak("How can I assist you today?")


# ==========================================
# Main Assistant
# ==========================================
def run_assistant():

    greet()

    while True:

        command = listen()

        # If nothing is heard
        if command == "":
            speak("I didn't hear anything. Please try again.")
            continue

        print(f"\nUser Command : {command}")

        # ----------------------------------
        # Greetings
        # ----------------------------------
        if "hello" in command or "hi" in command:
            speak("Hello Piyush! It's lovely to hear from you.")

        # ----------------------------------
        # Assistant Name
        # ----------------------------------
        elif "your name" in command or "who are you" in command:
            speak("My name is Shivans.")
            speak("I am your personal voice assistant.")
            speak("I'm here to help you with your daily tasks.")

        # ----------------------------------
        # Time
        # ----------------------------------
        elif "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}.")

        # ----------------------------------
        # Date
        # ----------------------------------
        elif "date" in command:
            today = datetime.now().strftime("%d %B %Y")
            speak(f"Today is {today}.")

        # ----------------------------------
        # Weather
        # ----------------------------------
        elif "weather" in command:
            speak("Please tell me the city name.")

            city = listen()

            if city != "":
                weather = get_weather(city)
                speak(weather)

        # ----------------------------------
        # News
        # ----------------------------------
        elif "news" in command or "headlines" in command:
            speak("Here are today's top headlines.")

            headlines = get_news()

            if isinstance(headlines, list):
                for headline in headlines[:5]:
                    speak(headline)
            else:
                speak(headlines)

        # ----------------------------------
        # Set Reminder
        # ----------------------------------
        elif "set reminder" in command or "remind me" in command:

            speak("What would you like me to remind you about?")

            reminder_text = listen()

            if reminder_text != "":
                message = add_reminder(reminder_text)
                speak(message)

        # ----------------------------------
        # Show Reminders
        # ----------------------------------
        elif "show reminders" in command or "my reminders" in command:

            reminders = show_reminders()

            speak("Here are your reminders.")

            print(reminders)

            speak(reminders)

        # ----------------------------------
        # How are you
        # ----------------------------------
        elif "how are you" in command:
            speak("I'm doing great.")
            speak("Thank you for asking.")
            speak("How are you today?")

        # ----------------------------------
        # Thank You
        # ----------------------------------
        elif "thank you" in command or "thanks" in command:
            speak("You're very welcome, Piyush.")
            speak("It's always my pleasure to help you.")

        # ----------------------------------
        # Compliment
        # ----------------------------------
        elif "good job" in command or "well done" in command:
            speak("Thank you so much, Piyush.")
            speak("I'm really happy that you liked my work.")

        # ----------------------------------
        # Exit
        # ----------------------------------
        elif "exit" in command or "stop" in command or "goodbye" in command:
            speak("Goodbye, Piyush.")
            speak("Take care of yourself.")
            speak("Have a wonderful day.")
            break

        # ----------------------------------
        # Unknown Command
        # ----------------------------------
        else:
            speak("I'm sorry.")
            speak("I don't know how to do that yet.")
            speak("Please try another command.")


# ==========================================
# Main Function
# ==========================================
if __name__ == "__main__":
    run_assistant()