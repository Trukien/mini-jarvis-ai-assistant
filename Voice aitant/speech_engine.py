import pyttsx3
import sounddevice as sd
from scipy.io.wavfile import write
from whisper_engine import transcribe
from utils import log_error

import tempfile
import numpy as np

# =========================
# TTS Engine
# =========================

engine = pyttsx3.init()

# =========================
# Audio Settings
# =========================

FS = 44100
DURATION = 6


# =========================
# Speak Function
# =========================

def speak(text):

    print(f"Assistant: {text}")

    engine.say(text[:300])

    engine.runAndWait()

    return text


# =========================
# Record Audio
# =========================

def record_audio():

    print("Listening... Speak now.")

    recording = sd.rec(
        int(DURATION * FS),
        samplerate=FS,
        channels=1,
        dtype='int16'
    )

    sd.wait()

    # Calculate volume
    volume_norm = np.linalg.norm(recording) / len(recording)

    print("Volume:", volume_norm)

    # Silence detection
    if volume_norm < 0.2:

        print("Silence detected")

        return None

    # Save temp wav
    temp_wav = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".wav"
    )

    write(temp_wav.name, FS, recording)

    return temp_wav.name


# =========================
# Listen Function
# =========================

def listen():

    try:

        audio_file = record_audio()

        if audio_file is None:
            return ""

        command = transcribe(audio_file)

        print(f"You said: {command}")

        return command.lower()

    except KeyboardInterrupt:

        print("Exiting...")

        exit()

    except Exception as e:

        print("Error:", e)

        log_error(e)

        speak("An error occurred.")

        return ""