import json
import time
from typing import Any, Dict, List

import pyautogui


def replay_actions(name: str = "task1") -> str:
    """
    Replay previously recorded keyboard/mouse actions.
    """
    file_path = f"data/actions_{name}.json"

    try:
        with open(file_path, encoding="utf-8") as f:
            actions: List[Dict[str, Any]] = json.load(f)
    except FileNotFoundError:
        return "I couldn't find any recorded task with that name."
    except Exception:
        return "I couldn't read the recorded actions file."

    if not actions:
        return "The recorded task is empty."

    start_time = actions[0]["time"]

    for event in actions:
        # wait the relative time between events
        delay = event["time"] - start_time
        if delay > 0:
            time.sleep(delay)
        start_time = event["time"]

        if event["type"] == "key":
            key_str = str(event["key"]).replace("'", "")
            if len(key_str) == 1:
                pyautogui.typewrite(key_str)
            # (for now we ignore special keys)
        elif event["type"] == "mouse":
            x, y = event["pos"]
            pyautogui.click(x, y)

    return "I've replayed your recorded task."

