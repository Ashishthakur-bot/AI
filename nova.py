import re
import socket
import webbrowser

import requests
import speech_recognition as sr

from automation.actions import execute_action
from voice.speak import speak
from brain import think
from memory.learning import learn
from memory.memory import save_memory
from intelligence.internet import search_web
from intelligence.personality import tone
from vision.vision import see
from emotion.emotion import detect_emotion
from cloud.cloud import sync_memory
from ml.intent_model import predict_intent


def _listen_once() -> str | None:
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio).lower()
        print(f"Heard: {text}")
        return text
    except Exception:
        return None


def listen_for_wake() -> str | None:
    """
    Wait for a phrase that contains the wake word 'nova'.

    Returns the full recognized text (e.g. 'nova open chrome') or None.
    """
    text = _listen_once()
    if text and "nova" in text:
        return text
    return None


def listen_for_command() -> str | None:
    """
    After waking, listen once for the actual command.
    """
    return _listen_once()


if __name__ == "__main__":
    user = "default_user"
    speak("Nova online and listening. Say 'nova' to wake me.")
    try:
        while True:
            # 1) Wait for wake word 'nova'
            wake_text = listen_for_wake()
            if not wake_text:
                continue

            # If user said 'nova open chrome' in one sentence, use the part after 'nova' as command
            command = wake_text.strip()
            if command.startswith("nova"):
                command = command.replace("nova", "", 1).strip()

            # If there is no command after 'nova', ask and listen again
            if not command:
                speak("Yes, what should I do?")
                text = listen_for_command()
                if not text:
                    continue
                command = text.strip()

            if not command:
                continue

            # 1) Learn everything you say
            learn(user, command)
            save_memory("last_command", command)

            # 1b) Predict high-level intent (for future ML-driven routing)
            intent_result = predict_intent(command)
            print(f"Intent: {intent_result.intent}")

            # 2) Try concrete system / app actions first
            response = execute_action(command)

            # 3) Extra abilities based on keywords
            if "what do you see" in command:
                objects = see()
                response = f"I can see: {', '.join(objects)}."

            elif "search web for" in command:
                query = command.replace("search web for", "").strip()
                body = search_web(query)
                response = f"From the web about {query}: {body}"

            elif "analyze emotion" in command:
                # example: "analyze emotion from audio.wav"
                parts = command.split("from", 1)
                if len(parts) == 2:
                    file = parts[1].strip()
                    emotion = detect_emotion(file)
                    response = f"The emotion in that audio sounds {emotion}."

            elif "weather" in command:
                # e.g. "what's the weather in London"
                city = command.replace("weather in", "").replace("what's the weather in", "").strip() or "your city"
                try:
                    body = search_web(f"current weather in {city}")
                    response = f"Here's what I found about the current weather in {city}: {body}"
                except Exception:
                    response = f"I couldn't fetch the weather information for {city}."

            elif "latest news" in command or "news about" in command:
                topic = command.replace("latest news", "").replace("news about", "").strip() or "today"
                try:
                    body = search_web(f"latest news {topic}")
                    response = f"Here are some details about the latest news {topic}: {body}"
                except Exception:
                    response = "I couldn't fetch the news at the moment."

            elif "movie details" in command or "movie detail" in command:
                title = command.replace("movie details", "").replace("movie detail", "").replace("for", "").strip()
                if not title:
                    response = "Which movie should I look up?"
                else:
                    try:
                        body = search_web(f"IMDb movie details for {title}")
                        response = f"From IMDb search for {title}: {body}"
                    except Exception:
                        response = f"I couldn't fetch details for the movie {title}."

            elif "wikipedia" in command or "on wikipedia" in command:
                topic = (
                    command.replace("search", "")
                    .replace("on wikipedia", "")
                    .replace("wikipedia", "")
                    .strip()
                )
                if not topic:
                    response = "What should I look up on Wikipedia?"
                else:
                    try:
                        body = search_web(f"{topic} wikipedia summary")
                        response = f"From Wikipedia about {topic}: {body}"
                    except Exception:
                        response = f"I couldn't fetch information about {topic} from Wikipedia."

            elif "ip address" in command or "ip addresses" in command:
                try:
                    hostname = socket.gethostname()
                    local_ip = socket.gethostbyname(hostname)
                except Exception:
                    local_ip = "unknown"
                try:
                    public_ip = requests.get("https://api.ipify.org", timeout=5).text
                except Exception:
                    public_ip = "unknown"
                response = f"Your local IP appears to be {local_ip}, and your public IP appears to be {public_ip}."

            elif command.startswith("calculate "):
                expr = command.replace("calculate ", "", 1).strip()
                allowed_chars = set("0123456789+-*/(). ")
                if not expr or any(ch not in allowed_chars for ch in expr):
                    response = "Please give me a simple mathematical expression using numbers and +, -, *, or /."
                else:
                    try:
                        result = eval(expr, {"__builtins__": {}}, {})
                        response = f"The result of {expr} is {result}."
                    except Exception:
                        response = "I couldn't calculate that expression."

            # 4) If response is generic fallback, ask the LLM brain
            if response.startswith("I heard you, but I don't have"):
                reply = think(command)
                style = tone(user)
                response = f"({style} mode) {reply}"

                # If the LLM reply contains a URL, automatically open the first one
                url_match = re.search(r"https?://\S+", reply)
                if url_match:
                    url = url_match.group(0).rstrip('.,!?)"\']')
                    try:
                        webbrowser.open(url)
                    except Exception:
                        pass

            print(f"Command: {command}")
            print(f"Nova: {response}")
            speak(response)

            # 5) Sync memory to cloud (optional; requires Firebase configured)
            try:
                sync_memory(user, {"last_command": command, "last_response": response})
            except Exception:
                pass

    except KeyboardInterrupt:
        print("Shutting down Nova.")
        speak("Shutting down. Goodbye.")