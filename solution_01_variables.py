"""Solution 1: Variables and Data Types

Run:
    python solutions/solution_01_variables.py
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


def make_greeting(name, age):
    return f"Hello, {name}! You are {age} years old."


def celsius_to_fahrenheit(c):
    return round(c * 9 / 5 + 32, 1)


def swap(a, b):
    return b, a


def describe_type(value):
    return type(value).__name__


def rectangle_area_perimeter(width, height):
    area = width * height
    perimeter = 2 * (width + height)
    return area, perimeter


def full_name(first, last):
    return f"{first.strip().title()} {last.strip().title()}"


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
