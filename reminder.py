# ==========================================================
# Reminder Module
# Author : Piyush Ranjan
# Description:
# Save reminders in a text file.
# ==========================================================

from datetime import datetime


REMINDER_FILE = "reminders.txt"


def add_reminder(reminder_text):
    """
    Save a reminder with date and time.
    """

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    with open(REMINDER_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{current_time}] {reminder_text}\n")

    return "Your reminder has been saved successfully."


def show_reminders():
    """
    Display all saved reminders.
    """

    try:
        with open(REMINDER_FILE, "r", encoding="utf-8") as file:
            reminders = file.readlines()

        if not reminders:
            return "You don't have any reminders."

        return "".join(reminders)

    except FileNotFoundError:
        return "No reminders found."


# ----------------------------------------------------------
# Testing
# ----------------------------------------------------------
if __name__ == "__main__":

    reminder = input("Enter your reminder: ")

    print(add_reminder(reminder))

    print("\nSaved Reminders:\n")

    print(show_reminders())