import re
from functools import wraps


DURATION_PATTERN = r"^[1-9][0-9]?$|^120$"


def validate_duration(value):
    return bool(re.match(DURATION_PATTERN, str(value)))


def log_action(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Running action: {function.__name__}")
        result = function(*args, **kwargs)
        print(f"[LOG] Finished action: {function.__name__}")
        return result

    return wrapper


def ask_int(prompt, default_value):
    while True:
        user_input = input(prompt).strip()

        if user_input == "":
            return default_value

        if validate_duration(user_input):
            return int(user_input)

        print("Please enter a number from 1 to 120.")