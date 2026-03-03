import json
import time
from typing import Any, Dict, List, Optional

from pynput import keyboard, mouse


_events: List[Dict[str, Any]] = []
_kb_listener: Optional[keyboard.Listener] = None
_mouse_listener: Optional[mouse.Listener] = None
_recording: bool = False


def _on_key_press(key: keyboard.Key) -> None:
    if not _recording:
        return
    _events.append(
        {
            "type": "key",
            "key": str(key),
            "time": time.time(),
        }
    )


def _on_click(x: int, y: int, button: mouse.Button, pressed: bool) -> None:
    if not _recording or not pressed:
        return
    _events.append(
        {
            "type": "mouse",
            "pos": (x, y),
            "button": str(button),
            "time": time.time(),
        }
    )


def start_recording() -> str:
    """
    Start recording keyboard and mouse events in the background.
    """
    global _kb_listener, _mouse_listener, _recording, _events

    if _recording:
        return "I'm already recording your actions."

    _events = []
    _recording = True

    _kb_listener = keyboard.Listener(on_press=_on_key_press)
    _mouse_listener = mouse.Listener(on_click=_on_click)

    _kb_listener.start()
    _mouse_listener.start()

    return "Started recording your actions. Tell me when to stop."


def stop_recording(name: str = "task1") -> str:
    """
    Stop recording and save the actions to data/actions_<name>.json.
    """
    global _kb_listener, _mouse_listener, _recording

    if not _recording:
        return "I'm not recording anything right now."

    _recording = False

    if _kb_listener is not None:
        _kb_listener.stop()
        _kb_listener = None
    if _mouse_listener is not None:
        _mouse_listener.stop()
        _mouse_listener = None

    if not _events:
        return "I didn't capture any actions to save."

    try:
        file_path = f"data/actions_{name}.json"
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(_events, f, indent=2)
        return f"I've saved your actions as {name}. You can ask me to run this task later."
    except Exception:
        return "I couldn't save your recorded actions. Please check that the data folder exists."

