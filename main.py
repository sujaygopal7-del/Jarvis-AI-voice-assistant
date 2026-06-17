import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os
import pyjokes
import psutil
import pyautogui

engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except Exception:
        return ""

speak("Jarvis is online")

while True:

    command = take_command()

    if command == "":
        continue

    elif "hello jarvis" in command:
        speak("Hello Sujay. How can I help you?")

    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "chatgpt" in command:
        speak("Opening ChatGPT")
        webbrowser.open("https://chatgpt.com")

    elif "whatsapp" in command:
        speak("Opening WhatsApp")
        webbrowser.open("https://web.whatsapp.com")

    elif "gmail" in command:
        speak("Opening Gmail")
        webbrowser.open("https://mail.google.com")

    elif "search" in command:
        query = command.replace("search", "").strip()
        speak("Searching for " + query)
        webbrowser.open(
            "https://www.google.com/search?q=" + query
        )

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is " + current_time)

    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + today)

    elif "calculator" in command:
        speak("Opening Calculator")
        os.system("calc")

    elif "notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "command prompt" in command:
        speak("Opening Command Prompt")
        os.system("start cmd")

    elif "joke" in command:
        joke = pyjokes.get_joke()
        print(joke)
        speak(joke)

    elif "battery" in command:
        battery = psutil.sensors_battery()

        if battery:
            percent = battery.percent
            speak(f"Battery percentage is {percent} percent")
        else:
            speak("Battery information is not available")

    elif "screenshot" in command:
        image = pyautogui.screenshot()
        image.save("screenshot.png")
        speak("Screenshot taken successfully")

    elif "who are you" in command:
        speak("I am Jarvis, your personal voice assistant.")

    elif "thank you" in command:
        speak("You are welcome.")

    elif "exit" in command or "bye" in command:
        speak("Goodbye Sujay")
        break

    else:
        speak("I did not understand that command")
