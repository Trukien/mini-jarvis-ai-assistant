import traceback
from datetime import datetime


def log_error(error):

    with open("error_logs.txt", "a") as file:

        file.write("\n")

        file.write(f"[{datetime.now()}]\n")

        file.write(str(error) + "\n")

        file.write(traceback.format_exc())

        file.write("\n----------------------\n")