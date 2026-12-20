"""Lab 6: Error Handling

Replace each `pass` with your code, then run:
    python labs/lab_06_error_handling.py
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


# Exercise 1
def safe_divide(a, b):
    """Return a / b, or None if b is zero. Use try/except ZeroDivisionError."""
    pass


# Exercise 2
def to_int(text, default=0):
    """Convert text to int. If it is not a valid number, return `default`.
    to_int("42") -> 42, to_int("abc") -> 0, to_int("abc", -1) -> -1.
    """
    pass


# Exercise 3
def get_item(items, index, default=None):
    """Return items[index], or `default` if the index is out of range (IndexError)."""
    pass


# Exercise 4
def validate_age(age):
    """Return age if 0 <= age <= 120, otherwise raise ValueError("Invalid age")."""
    pass


# Exercise 5
def read_text_safely(path):
    """Return the file's text, or the string "File not found" if it does not exist."""
    pass


# Exercise 6
def sum_valid_numbers(values):
    """Add up the values that can be turned into floats; skip the rest (no crash).
    sum_valid_numbers(["1", "x", "2.5", None]) -> 3.5
    Hint: catch (ValueError, TypeError).
    """
    pass


# Exercise 7 (the exception class is given, use it in the function)
class NegativeNumberError(Exception):
    """Raised when a number must not be negative."""


def sqrt_positive(x):
    """Return the square root of x (x ** 0.5). If x < 0 raise NegativeNumberError."""
    pass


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
