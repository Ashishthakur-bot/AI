import pyttsx3


_engine = pyttsx3.init("sapi5")
_voices = _engine.getProperty("voices")

# Select voice (0 = male, 1 = female)
if len(_voices) > 1:
    _engine.setProperty("voice", _voices[1].id)

_engine.setProperty("rate", 170)
_engine.setProperty("volume", 100)


def _safe_engine_say(engine: pyttsx3.Engine, text: str) -> None:
    # Truncate extremely long responses to avoid engine issues
    if len(text) > 500:
        text = text[:500]
    engine.say(text)
    engine.runAndWait()


def speak(text: str) -> None:
    """
    Text-to-speech with basic robustness:
    - Truncates very long responses
    - Re-initializes the engine if it crashes once
    """
    global _engine
    try:
        _safe_engine_say(_engine, text)
    except Exception:
        # Re-initialize once if something went wrong
        try:
            _engine = pyttsx3.init("sapi5")
            _safe_engine_say(_engine, text)
        except Exception:
            # If TTS is completely unavailable, just fail silently
            pass
