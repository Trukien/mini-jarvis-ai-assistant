from actions import *
from ai_engine import ask_ai
from memory import save_memory, get_memory


def process_command(command):

    
    if "youtube" in command:
        return open_youtube()

    elif "google" in command:
        return open_google()

    elif "time" in command:
        return tell_time()

    elif "notepad" in command:
        return open_notepad()

    elif "vscode" in command:
        return open_vscode()

    elif "screenshot" in command:
        return take_screenshot()

    elif "search" in command:

        query = command.replace("search", "")

        return search_google(query)

    elif "exit" in command:

        message = "Goodbye"

        speak(message)

        return "EXIT"
    
    elif "my name is" in command:

        name = command.replace(
            "my name is",
            ""
        ).strip()

        save_memory("username", name)

        message = f"Nice to meet you {name}"

        speak(message)

        return message
    
    elif "hello" in command:

        username = get_memory("username")

        if username:

            message = f"Welcome back {username}"

        else:

            message = "Hello"

        speak(message)

        return message
    
    elif "calculator" in command:
        return open_calculator()

    elif "camera" in command:
        return open_camera()

    elif "downloads" in command:
        return open_downloads()

    elif "shutdown" in command:
        return shutdown_pc()

    elif "restart" in command:
        return restart_pc()

    elif "battery" in command:
        return battery_status()

    else:

        message = "I did not understand the command"

        speak(message)

        return message