from dataclasses import dataclass
from typing import Dict, List, Tuple

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC


@dataclass
class IntentResult:
    intent: str
    score: float


_TRAINING_DATA: List[Tuple[str, str]] = [
    # Wake / sleep
    ("hey nova", "WAKE"),
    ("nova", "WAKE"),
    ("go to sleep", "SLEEP"),
    ("stop listening", "SLEEP"),
    # Open apps
    ("open chrome", "OPEN_APP"),
    ("launch chrome", "OPEN_APP"),
    ("open browser", "OPEN_APP"),
    ("start spotify", "OPEN_APP"),
    ("open whatsapp", "OPEN_APP"),
    # Play media
    ("play music", "PLAY_MEDIA"),
    ("play my playlist", "PLAY_MEDIA"),
    ("play shape of you on youtube", "PLAY_MEDIA"),
    ("pause music", "MEDIA_CONTROL"),
    ("resume music", "MEDIA_CONTROL"),
    ("next song", "MEDIA_CONTROL"),
    ("previous track", "MEDIA_CONTROL"),
    # System control
    ("increase volume", "SYSTEM_CONTROL"),
    ("decrease volume", "SYSTEM_CONTROL"),
    ("mute sound", "SYSTEM_CONTROL"),
    ("set brightness to 50 percent", "SYSTEM_CONTROL"),
    ("shutdown system", "SYSTEM_CONTROL"),
    ("restart the pc", "SYSTEM_CONTROL"),
    # Messaging
    ("send whatsapp message", "MESSAGE"),
    ("send message to john on whatsapp", "MESSAGE"),
    ("read my latest whatsapp messages", "MESSAGE_READ"),
    # Reminders / alarms
    ("set alarm for 7 am", "ALARM_SET"),
    ("remind me to call mom at 5 pm", "REMINDER_SET"),
    ("cancel my alarm", "ALARM_CANCEL"),
    # Search / info
    ("search google for artificial intelligence", "WEB_SEARCH"),
    ("who is elon musk", "INFO"),
    ("what is quantum computing", "INFO"),
    # Notes / todo
    ("take a note buy milk", "NOTE_ADD"),
    ("add to my to do list", "TODO_ADD"),
    ("show my to do list", "TODO_LIST"),
    # Weather / time
    ("what is the weather today", "WEATHER"),
    ("what time is it", "TIME"),
    # General chat
    ("tell me a joke", "CHAT"),
    ("explain quantum computing", "CHAT"),
]


_texts = [t for t, _ in _TRAINING_DATA]
_labels = [y for _, y in _TRAINING_DATA]

_pipeline: Pipeline = Pipeline(
    [
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
        ("clf", LinearSVC()),
    ]
)
_pipeline.fit(_texts, _labels)


def predict_intent(text: str) -> IntentResult:
    """
    Predict high-level intent label for a user utterance.
    """
    if not text.strip():
        return IntentResult(intent="UNKNOWN", score=0.0)

    label = _pipeline.predict([text])[0]

    # LinearSVC doesn't give probability; for now we return a dummy score of 1.0
    return IntentResult(intent=str(label), score=1.0)

