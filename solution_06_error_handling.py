"""Solution 6: Error Handling

Run:
    python solutions/solution_06_error_handling.py
"""


def check(label, func, expected):
    try:
        got = func()
    except Exception as e:
        print(f"FAIL  {label} -> error: {type(e).__name__}: {e}")
        return
    if got == expected:
        print(f"PASS  {label}")
    else:
        print(f"FAIL  {label} -> got {got!r}, expected {expected!r}")


def check_raises(label, func, exc_type):
    try:
        func()
    except exc_type:
        print(f"PASS  {label}")
    except Exception as e:
        print(f"FAIL  {label} -> raised {type(e).__name__}, expected {exc_type.__name__}")
    else:
        print(f"FAIL  {label} -> no error was raised")


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def to_int(text, default=0):
    try:
        return int(text)
    except ValueError:
        return default


def get_item(items, index, default=None):
    try:
        return items[index]
    except IndexError:
        return default


def validate_age(age):
    if not 0 <= age <= 120:
        raise ValueError("Invalid age")
    return age


def read_text_safely(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "File not found"


def sum_valid_numbers(values):
    total = 0.0
    for v in values:
        try:
            total += float(v)
        except (ValueError, TypeError):
            continue
    return total


class NegativeNumberError(Exception):
    """Raised when a number must not be negative."""


def sqrt_positive(x):
    if x < 0:
        raise NegativeNumberError("Number must not be negative")
    return x ** 0.5


if __name__ == "__main__":
    check("1. safe_divide", lambda: safe_divide(10, 2), 5.0)
    check("1. safe_divide by zero", lambda: safe_divide(10, 0), None)
    check("2. to_int (valid)", lambda: to_int("42"), 42)
    check("2. to_int (invalid)", lambda: to_int("abc"), 0)
    check("2. to_int (custom default)", lambda: to_int("abc", -1), -1)
    check("3. get_item (ok)", lambda: get_item([10, 20], 1), 20)
    check("3. get_item (out of range)", lambda: get_item([10, 20], 5, "none"), "none")
    check("4. validate_age (ok)", lambda: validate_age(25), 25)
    check_raises("4. validate_age (negative)", lambda: validate_age(-1), ValueError)
    check_raises("4. validate_age (too big)", lambda: validate_age(200), ValueError)
    check("5. read_text_safely (missing)", lambda: read_text_safely("no_such_file_12345.txt"), "File not found")
    check("6. sum_valid_numbers", lambda: sum_valid_numbers(["1", "x", "2.5", None]), 3.5)
    check("7. sqrt_positive (ok)", lambda: sqrt_positive(9), 3.0)
    check_raises("7. sqrt_positive (negative)", lambda: sqrt_positive(-4), NegativeNumberError)
