import speech_recognition as sr
import pyttsx3
import webbrowser
import requests
import feedparser
from datetime import datetime

# ==========================
# TEXT TO SPEECH
# ==========================
engine = pyttsx3.init(driverName='sapi5')

def speak(text):
    print("Assistant:", text)

    engine.stop()
    engine.say(str(text))
    engine.runAndWait()

# ==========================
# WEATHER FUNCTION
# ==========================

def get_weather(city):
    try:
        url = f"https://wttr.in/{city}?format=3"

        response = requests.get(url)

        weather = response.text

        print(weather)
        speak(weather)

    except Exception as e:
        print("Weather Error:", e)
        speak("Unable to get weather information")

# ==========================
# NEWS FUNCTION
# ==========================
import time

def get_news():
    try:
        news_feed = feedparser.parse(
            "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en"
        )

        if len(news_feed.entries) == 0:
            speak("No news found")
            return

        speak("Here are the top news headlines")

        for i, entry in enumerate(news_feed.entries[:5], start=1):
            headline = entry.title

            print(f"{i}. {headline}")

            speak(headline)
            time.sleep(1)   # VERY IMPORTANT FIX

    except Exception as e:
        print("News Error:", e)
        speak("Unable to fetch news")

# ==========================
# REMINDER FUNCTION
# ==========================

def set_reminder(reminder_text):
    try:
        with open("reminders.txt", "a") as file:
            file.write(reminder_text + "\n")

        speak("Reminder saved")

    except Exception as e:
        print("Reminder Error:", e)
        speak("Unable to save reminder")

def show_reminders():
    try:
        with open("reminders.txt", "r") as file:
            reminders = file.readlines()

        if reminders:
            speak("Your reminders are")

            for reminder in reminders:
                reminder = reminder.strip()

                print(reminder)
                speak(reminder)

        else:
            speak("No reminders found")

    except FileNotFoundError:
        speak("No reminders found")

# ==========================
# SPEECH RECOGNITION
# ==========================

recognizer = sr.Recognizer()

speak("Voice Assistant Started")

while True:

    try:
        with sr.Microphone() as source:

            print("\nListening...")

            recognizer.adjust_for_ambient_noise(source, duration=1)

            audio = recognizer.listen(source)

            command = recognizer.recognize_google(audio).lower()

            print("You said:", command)

            # ==========================
            # COMMANDS
            # ==========================

            if "hello" in command:
                speak("Hello! How are you?")

            elif "time" in command:
                current_time = datetime.now().strftime("%I:%M %p")
                speak("The current time is " + current_time)

            elif "date" in command:
                today = datetime.now().strftime("%d %B %Y")
                speak("Today's date is " + today)

            elif "youtube" in command:
                speak("Opening YouTube")
                webbrowser.open("https://www.youtube.com")

            elif "google" in command:
                speak("Opening Google")
                webbrowser.open("https://www.google.com")

            elif "chatgpt" in command:
                speak("Opening ChatGPT")
                webbrowser.open("https://chatgpt.com")

            elif "gmail" in command:
                speak("Opening Gmail")
                webbrowser.open("https://mail.google.com")

            elif "weather in" in command:
                city = command.replace("weather in", "").strip()
                get_weather(city)

            elif "weather" in command:
                get_weather("Vijayawada")

            elif "news" in command:
                get_news()

            elif "set reminder" in command:
                reminder = command.replace("set reminder", "").strip()

                if reminder:
                    set_reminder(reminder)
                else:
                    speak("Please tell me the reminder")

            elif "show reminders" in command:
                show_reminders()

            elif "exit" in command or "stop" in command:
                speak("Goodbye")
                break

            else:
                speak("I heard " + command)

    except Exception as e:
        print("Error:", e)
        speak("Please say that again")











