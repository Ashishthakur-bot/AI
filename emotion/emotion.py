import librosa
import numpy as np

def detect_emotion(file):

    y, sr = librosa.load(file)
    energy = np.mean(librosa.feature.rms(y=y))

    if energy > 0.1:
        return "excited"
    elif energy < 0.02:
        return "sad"
    else:
        return "neutral"