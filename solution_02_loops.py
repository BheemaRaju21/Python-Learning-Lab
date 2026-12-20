"""Solution 2: Loops

Run:
    python solutions/solution_02_loops.py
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


def sum_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def multiplication_table(n):
    rows = []
    for i in range(1, 11):
        rows.append(f"{n} x {i} = {n * i}")
    return rows


def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count


def fizzbuzz(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)
    return result


def find_first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n
    return None


def sum_of_evens(numbers):
    total = 0
    for n in numbers:
        if n % 2 != 0:
            continue
        total += n
    return total


def triangle(n):
    rows = []
    for i in range(1, n + 1):
        rows.append("*" * i)
    return rows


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
