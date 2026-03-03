import os
import shutil
import subprocess
import webbrowser
from datetime import datetime
from urllib.parse import quote_plus

import pyautogui
import pywhatkit

from automation.recorder import start_recording, stop_recording
from automation.playback import replay_actions


# You can customize these paths to your own games.
GAME_PATHS = {
    # "valorant": r"C:\Path\To\VALORANT.exe",
    # "gta 5": r"C:\Path\To\GTAV.exe",
}


def execute_action(command: str) -> str:
    """
    Map natural language commands to concrete desktop / web actions.
    """
    command = command.lower()
    print(f"Executing: {command}")  # Helpful for debugging

    # --- 0. RECORD / REPLAY AUTOMATION TASKS ---
    if "start recording task" in command or "start recording my actions" in command:
        return start_recording()

    if "stop recording task" in command or "stop recording my actions" in command:
        # optional simple name handling: "stop recording task one"
        name = "task1"
        if "one" in command:
            name = "task1"
        elif "two" in command or "2" in command:
            name = "task2"
        return stop_recording(name=name)

    if "run my task" in command or "run recorded task" in command:
        # default to task1 for now
        return replay_actions(name="task1")

    # --- 0b. VOICE CONTROLLED KEYBOARD / MOUSE ---
    if "move mouse" in command:
        # e.g. "move mouse left", "move mouse right by 200"
        distance = 200
        if "by 50" in command:
            distance = 50
        elif "by 100" in command:
            distance = 100
        elif "by 300" in command:
            distance = 300

        dx, dy = 0, 0
        if "left" in command:
            dx = -distance
        elif "right" in command:
            dx = distance
        elif "up" in command:
            dy = -distance
        elif "down" in command:
            dy = distance

        try:
            pyautogui.moveRel(dx, dy, duration=0.2)
            return f"Moving mouse {('left' if dx < 0 else 'right' if dx > 0 else 'up' if dy < 0 else 'down' if dy > 0 else '')}."
        except Exception:
            return "I couldn't move the mouse. PyAutoGUI may not be allowed to control your screen."

    if "click mouse" in command or "left click" in command:
        try:
            pyautogui.click()
            return "Clicking the mouse."
        except Exception:
            return "I couldn't click the mouse."

    if "double click" in command:
        try:
            pyautogui.doubleClick()
            return "Double-clicking the mouse."
        except Exception:
            return "I couldn't double-click the mouse."

    if command.startswith("type "):
        text_to_type = command.replace("type ", "", 1)
        if not text_to_type:
            return "What should I type?"
        try:
            pyautogui.typewrite(text_to_type)
            return f"Typing: {text_to_type}"
        except Exception:
            return "I couldn't type on the keyboard."

    # --- 1. MEDIA & ENTERTAINMENT / DIRECT SITES ---
    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "I've opened YouTube for you."

    if "open chat gpt" in command or "open chatgpt" in command:
        webbrowser.open("https://chatgpt.com")
        return "I've opened ChatGPT in your browser."

    # Generic 'play ...' on YouTube
    if "play" in command:
        song = command.replace("play", "").strip()
        if not song:
            song = "trending songs"
        try:
            pywhatkit.playonyt(song)
        except Exception:
            # Fallback: open YouTube search directly in default browser
            url = f"https://www.youtube.com/results?search_query={quote_plus(song)}"
            webbrowser.open(url)
        return f"I've opened YouTube for {song}. What should I do next?"

    # --- 2. BROWSING & SEARCH ---
    if "search for" in command:
        query = command.replace("search for", "").strip()
        if not query:
            return "What should I search for?"
        try:
            pywhatkit.search(query)
        except Exception:
            # Fallback: open Google search directly
            url = f"https://www.google.com/search?q={quote_plus(query)}"
            webbrowser.open(url)
        return f"I'm searching Google for {query}. Anything else you want me to look up?"

    if "open website" in command:
        site = command.replace("open website", "").strip()
        if not site:
            return "Which website should I open?"
        webbrowser.open(f"https://www.{site}.com")
        return f"I've opened {site} in your browser. What should I do there?"

    # --- 3. SYSTEM APPLICATIONS / GAMES ---
    if "open chrome" in command:
        # Try several common methods to launch Chrome
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        ]

        for path in chrome_paths:
            if os.path.exists(path):
                try:
                    os.startfile(path)
                    return "I've opened Google Chrome. What would you like to do there?"
                except OSError:
                    continue

        # Try using PATH
        if shutil.which("chrome"):
            try:
                subprocess.Popen("chrome")
                return "I've opened Google Chrome via system path."
            except Exception:
                pass

        # Final fallback: open Google in default browser
        webbrowser.open("https://www.google.com")
        return "I couldn't find Chrome directly, so I've opened Google in your default browser instead."

    if "open notepad" in command:
        subprocess.Popen("notepad.exe")
        return "Opening Notepad."

    if "open calculator" in command:
        subprocess.Popen("calc.exe")
        return "Opening Calculator."

    if "open game" in command or "play game" in command:
        name = (
            command.replace("open game", "")
            .replace("play game", "")
            .strip()
            .lower()
        )
        if not name:
            return "Which game should I open?"

        path = GAME_PATHS.get(name)
        if path and os.path.exists(path):
            try:
                os.startfile(path)
                return f"Opening the game {name}."
            except OSError:
                return f"I found {name} but couldn't start it."
        return f"I don't know where the game {name} is installed. Please update my game paths."

    # --- 3b. EMAIL / WHATSAPP ---
    if "send email" in command:
        # This opens the default mail client with a new message window.
        webbrowser.open("mailto:")
        return "I've opened your email client. You can compose and send the email."

    if "send whatsapp" in command or "send whatsApp" in command:
        # Very simple handling: expect a number in the command and open WhatsApp Web chat.
        digits = "".join(ch for ch in command if ch.isdigit())
        if not digits:
            webbrowser.open("https://web.whatsapp.com")
            return "I've opened WhatsApp Web. You can choose the contact and send your message."

        webbrowser.open(f"https://wa.me/{digits}")
        return f"I've opened a WhatsApp chat for {digits}. You can send your message there."

    # --- 4. SYSTEM INFORMATION ---
    if "time" in command:
        now = datetime.now().strftime("%H:%M")
        return f"The current time is {now}."

    # --- 5. POWER COMMANDS ---
    if "shutdown system" in command:
        os.system("shutdown /s /t 60")
        return "Shutting down in 60 seconds. Say 'abort shutdown' to stop."

    if "abort shutdown" in command:
        os.system("shutdown /a")
        return "Shutdown cancelled."

    # --- 6. FALLBACK (If no command matches) ---
    return "I heard you, but I don't have a specific system action for that yet."