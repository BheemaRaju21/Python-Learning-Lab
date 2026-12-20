"""Lab 2: Loops

Replace each `pass` with your code, then run:
    python labs/lab_02_loops.py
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
def sum_to_n(n):
    """Return 1 + 2 + ... + n using a for loop. sum_to_n(5) -> 15, sum_to_n(0) -> 0."""
    pass


# Exercise 2
def multiplication_table(n):
    """Return a list of 10 strings: multiplication_table(3) -> ["3 x 1 = 3", ..., "3 x 10 = 30"]."""
    pass


# Exercise 3
def count_vowels(text):
    """Count a, e, i, o, u (any case). count_vowels("Hello World") -> 3."""
    pass


# Exercise 4
def fizzbuzz(n):
    """Return a list for 1..n. Multiples of 3 -> "Fizz", of 5 -> "Buzz", of both -> "FizzBuzz",
    otherwise the number itself. fizzbuzz(5) -> [1, 2, "Fizz", 4, "Buzz"].
    """
    pass


# Exercise 5
def find_first_even(numbers):
    """Return the first even number, or None if there is none. Use break or return inside the loop."""
    pass


# Exercise 6
def sum_of_evens(numbers):
    """Add up only the even numbers. Use `continue` to skip the odd ones."""
    pass


# Exercise 7
def triangle(n):
    """Return n strings of stars: triangle(3) -> ["*", "**", "***"]."""
    pass


if __name__ == "__main__":
    check("1. sum_to_n (5)", lambda: sum_to_n(5), 15)
    check("1. sum_to_n (0)", lambda: sum_to_n(0), 0)
    check("2. multiplication_table", lambda: (lambda t: (t[0], t[-1], len(t)))(multiplication_table(3)),
          ("3 x 1 = 3", "3 x 10 = 30", 10))
    check("3. count_vowels (Hello World)", lambda: count_vowels("Hello World"), 3)
    check("3. count_vowels (PYTHON)", lambda: count_vowels("PYTHON"), 1)
    check("4. fizzbuzz (5)", lambda: fizzbuzz(5), [1, 2, "Fizz", 4, "Buzz"])
    check("4. fizzbuzz (15 last)", lambda: fizzbuzz(15)[-1], "FizzBuzz")
    check("5. find_first_even", lambda: find_first_even([1, 3, 6, 8]), 6)
    check("5. find_first_even (none)", lambda: find_first_even([1, 3]), None)
    check("6. sum_of_evens", lambda: sum_of_evens([1, 2, 3, 4, 5, 6]), 12)
    check("7. triangle", lambda: triangle(3), ["*", "**", "***"])
