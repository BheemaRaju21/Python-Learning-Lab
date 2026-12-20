"""Lab 3: Functions

Replace each `pass` with your code, then run:
    python labs/lab_03_functions.py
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
def square(n):
    """Return n * n."""
    pass


# Exercise 2
def greet(name, greeting="Hello"):
    """Return "<greeting>, <name>!". The greeting defaults to "Hello"."""
    pass


# Exercise 3
def average(*numbers):
    """Return the average of any number of arguments. average() -> 0, average(1, 2, 3) -> 2.0."""
    pass


# Exercise 4
def min_max(numbers):
    """Return (smallest, largest) of a list."""
    pass


# Exercise 5
def apply_twice(func, x):
    """Call func on x, then call func on the result. apply_twice(lambda n: n + 3, 10) -> 16."""
    pass


# Exercise 6
def factorial(n):
    """Return n! using recursion. factorial(5) -> 120, factorial(0) -> 1."""
    pass


if __name__ == "__main__":
    check("1. square", lambda: square(7), 49)
    check("2. greet (default)", lambda: greet("Asha"), "Hello, Asha!")
    check("2. greet (custom)", lambda: greet(name="Ravi", greeting="Hi"), "Hi, Ravi!")
    check("3. average", lambda: average(1, 2, 3), 2.0)
    check("3. average (no args)", lambda: average(), 0)
    check("4. min_max", lambda: min_max([4, 1, 9, 3]), (1, 9))
    check("5. apply_twice", lambda: apply_twice(lambda n: n + 3, 10), 16)
    check("5. apply_twice (upper)", lambda: apply_twice(str.upper, "hi"), "HI")
    check("6. factorial (5)", lambda: factorial(5), 120)
    check("6. factorial (0)", lambda: factorial(0), 1)
