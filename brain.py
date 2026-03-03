import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def think(prompt: str) -> str:
    """
    Ask the local LLM (Ollama) to answer in a Jarvis-like assistant style.
    """
    styled_prompt = (
        "You are an AI assistant similar to Marvel's JARVIS: concise, polite, "
        "and slightly formal. Answer the user in that style.\n\n"
        f"User: {prompt}\n"
        "Assistant:"
    )

    payload = {
        "model": "llama3",
        "prompt": styled_prompt,
        "stream": False,
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        return response.json().get("response", "").strip() or "I couldn't think of a reply."
    except Exception:
        return "My higher brain is currently offline. I can still perform system actions for you."
