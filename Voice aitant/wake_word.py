from speech_engine import listen, speak

WAKE_WORDS = [
    "hey jarvis",
    "jarvis"
]


def detect_wake_word():

    print("Waiting for wake word...")

    while True:

        text = listen()

        if not text:
            continue

        print("Detected:", text)

        for word in WAKE_WORDS:

            if word in text:

                speak("Yes?")

                return True