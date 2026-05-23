from speech_engine import listen, speak
from command_processor import process_command


def main():

    speak("Voice assistant started")

    running = True

    while running:

        command = listen()

        if not command:
            continue

        running = process_command(command)


if __name__ == "__main__":
    main()