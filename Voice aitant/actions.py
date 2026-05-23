import webbrowser
import os
import subprocess
import pyautogui
import psutil
from datetime import datetime
from speech_engine import speak
import datetime

def battery_status():

    battery = psutil.sensors_battery()

    percent = battery.percent

    message = f"Battery is at {percent} percent"

    speak(message)

    return message

def open_calculator():

    message = "Opening Calculator"

    speak(message)

    os.system("calc")

    return message

def open_camera():

    message = "Opening Camera"

    speak(message)

    os.system("start microsoft.windows.camera:")

    return message

def open_downloads():

    message = "Opening Downloads Folder"

    speak(message)

    downloads = os.path.join(
        os.path.expanduser("~"),
        "Downloads"
    )

    os.startfile(downloads)

    return message

def shutdown_pc():

    message = "Shutting down computer"

    speak(message)

    os.system("shutdown /s /t 5")

    return message

def restart_pc():

    message = "Restarting computer"

    speak(message)

    os.system("shutdown /r /t 5")

    return message

def search_google(query):

    webbrowser.open(
        f"https://www.google.com/search?q={query}"
    )

    message = f"Searching Google for {query}"

    speak(message)

    return message

def take_screenshot():

    filename = f"screenshot_{datetime.now().strftime('%H%M%S')}.png"

    screenshot = pyautogui.screenshot()

    screenshot.save(filename)

    message = "Screenshot captured"

    speak(message)

    return message

def open_vscode():

    message = "Opening VS Code"

    speak(message)

    subprocess.Popen("code")

    return message

def open_youtube():

    message = "Opening YouTube"

    speak(message)

    webbrowser.open("https://youtube.com")

    return message

def open_google():

    message = "Opening Google"

    speak(message)

    webbrowser.open("https://google.com")

    return message

def tell_time():

    from datetime import datetime

    now = datetime.now()

    hour = now.strftime("%I")
    minute = now.strftime("%M")
    period = now.strftime("%p")

    message = f"The time is {hour} {minute} {period}"

    speak(message)

    return message

def open_notepad():
    speak("Opening Notepad")

    os.system("notepad")