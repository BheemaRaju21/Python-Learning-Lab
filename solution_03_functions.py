"""Solution 3: Functions

Run:
    python solutions/solution_03_functions.py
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


def square(n):
    return n * n


def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


def average(*numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def min_max(numbers):
    return min(numbers), max(numbers)


def apply_twice(func, x):
    return func(func(x))


def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)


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
