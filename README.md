## NOVA AI – Voice Assistant

NOVA is a local voice assistant that can listen for a wake‑word, execute actions on your Windows machine, and talk back using text‑to‑speech.

### 1. Prerequisites

- **Python**: 3.9–3.11 recommended  
- **Windows** (for the current setup and `pyttsx3` SAPI5 voice)  
- A working **microphone**

### 2. Install dependencies

From the project root (`D:\projects\NOVA AI`):

```bash
python -m venv .venv
.venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

> Note: `SpeechRecognition` uses `PyAudio` for microphone access; if install fails, install a prebuilt PyAudio wheel for your Python version, then re‑run `pip install -r requirements.txt`.

If you want the **LLM brain** to answer open‑ended questions, run an Ollama server with a `llama3` model on `http://localhost:11434` as expected by `brain.py`.

### 3. Running NOVA (voice assistant)

From the project root with the virtual environment activated:

```bash
python nova.py
```

You should hear “Nova ready.” and see in the console:

> `Nova is active and listening... Say 'hey nova' followed by your command.`

Then speak commands like:

- “**hey nova play lo‑fi music on youtube**”
- “**hey nova open chrome**”

NOVA will route the command through `automation/actions.py`, perform the action (e.g. play on YouTube, open Chrome), and respond via text‑to‑speech.

### 4. Testing the LLM brain (text only)

You can test only the LLM part without using the microphone:

```bash
python test_brain.py
```

Type your questions; responses come from `brain.py` (Ollama).

### 5. Optional modules

The project includes additional capabilities (vision, emotion, memory, cloud sync, GUI HUD, etc.) in modules like:

- `vision/vision.py` (YOLOv8 + webcam)
- `emotion/emotion.py` (basic audio emotion detection)
- `memory/*` (JSON‑based user/memory storage)
- `cloud/cloud.py` (Firebase sync – requires a `firebase.json` service account and a real `databaseURL`)
- `gui/hud.py` (CustomTkinter HUD window)

These are not strictly required to run the basic voice assistant but can be integrated as needed.

