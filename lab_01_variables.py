"""Lab 1: Variables and Data Types

Replace each `pass` with your code, then run:
    python labs/lab_01_variables.py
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


# Exercise 1
def make_greeting(name, age):
    """Return: Hello, <name>! You are <age> years old.
    Example: make_greeting("Asha", 21) -> "Hello, Asha! You are 21 years old."
    Hint: use an f-string.
    """
    pass


# Exercise 2
def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit (F = C * 9/5 + 32), rounded to 1 decimal."""
    pass


# Exercise 3
def swap(a, b):
    """Return the two values swapped as a tuple: swap(1, 2) -> (2, 1)."""
    pass


# Exercise 4
def describe_type(value):
    """Return the type name as a string: describe_type(3.5) -> "float"."""
    pass


# Exercise 5
def rectangle_area_perimeter(width, height):
    """Return (area, perimeter) as a tuple."""
    pass


# Exercise 6
def full_name(first, last):
    """Clean and join names: full_name("  asha ", "RAO") -> "Asha Rao".
    Hint: strip() and title().
    """
    pass


if __name__ == "__main__":
    check("1. make_greeting", lambda: make_greeting("Asha", 21), "Hello, Asha! You are 21 years old.")
    check("2. celsius_to_fahrenheit (0)", lambda: celsius_to_fahrenheit(0), 32.0)
    check("2. celsius_to_fahrenheit (100)", lambda: celsius_to_fahrenheit(100), 212.0)
    check("2. celsius_to_fahrenheit (37)", lambda: celsius_to_fahrenheit(37), 98.6)
    check("3. swap", lambda: swap(1, 2), (2, 1))
    check("4. describe_type (float)", lambda: describe_type(3.5), "float")
    check("4. describe_type (str)", lambda: describe_type("hi"), "str")
    check("4. describe_type (bool)", lambda: describe_type(True), "bool")
    check("5. rectangle_area_perimeter", lambda: rectangle_area_perimeter(3, 4), (12, 14))
    check("6. full_name", lambda: full_name("  asha ", "RAO"), "Asha Rao")
