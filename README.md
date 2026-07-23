# 🎤 Shivans - Voice-Activated Personal Assistant

## 📖 Project Overview

Shivans is a Python-based Voice-Activated Personal Assistant developed as part of the **QSkill Python Developer Internship**.

The assistant uses **Speech Recognition** and **Text-to-Speech** technologies to interact with users. It can perform useful daily tasks such as telling the current time and date, checking the weather, reading the latest news, and managing reminders through voice commands.

---

## ✨ Features

- 🎙️ Voice Command Recognition
- 🔊 Text-to-Speech Response
- 🌦️ Check Weather Information
- 📰 Read Latest News Headlines
- ⏰ Set Reminders
- 📋 Show Saved Reminders
- 🕒 Tell Current Time
- 📅 Tell Current Date
- 👋 Interactive Greeting and Exit

---

## 🛠️ Technologies Used

- Python 3
- SpeechRecognition
- PyAudio
- pyttsx3
- Requests
- OpenWeatherMap API
- NewsAPI

---

## 📁 Project Structure

```
Voice-Activated-Personal-Assistant/
│
├── assistant.py
├── speech.py
├── weather.py
├── news.py
├── reminder.py
├── config.py
├── requirements.txt
├── README.md
└── reminders.txt
```

---

## ▶️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/Voice-Activated-Personal-Assistant.git
```

2. Move to the project folder:

```bash
cd Voice-Activated-Personal-Assistant
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## ▶️ Configuration

Open `config.py` and add your API keys:

```python
WEATHER_API_KEY = "YOUR_OPENWEATHER_API_KEY"
NEWS_API_KEY = "YOUR_NEWS_API_KEY"
```

---

## ▶️ Run the Project

```bash
python assistant.py
```

---

## 🎤 Example Voice Commands

- Hello
- What is your name?
- What is the time?
- What is today's date?
- What's the weather?
- Tell me the news.
- Set reminder.
- Show reminders.
- Thank you.
- Goodbye.

---

## 📸 Output

The assistant listens to your voice, recognizes your command, and responds using speech. It can:

- Speak the current time and date
- Provide weather updates
- Read the latest news headlines
- Save reminders
- Display saved reminders

---
## 👨‍💻 Author
**Piyush Ranjan**

Developed as part of the **QSkill Python Developer Internship**.
---
## 📄 License
This project is developed for educational and learning purposes as part of the QSkill Python Developer Internship.
