import webbrowser
import os

def route(command):

    if "open youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    elif "open google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google"

    elif "open chrome" in command:
        os.system("start chrome")
        return "Opening Chrome"

    elif "shutdown" in command:
        os.system("shutdown /s /t 5")
        return "Shutting down system"

    return None