def ask_text(prompt, default=None):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        if default is not None:
            return default
        print("This field cannot be empty.")


def ask_number(prompt, kind, low, high, default=None):
    while True:
        value = input(prompt).strip()
        if not value and default is not None:
            return default
        try:
            number = kind(value)
            if low <= number <= high:
                return number
        except ValueError:
            pass
        print(f"Enter a number from {low} to {high}.")


def ask_roll():
    return ask_number("Roll number: ", int, 1, 999999)
