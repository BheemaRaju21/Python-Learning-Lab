# Lesson 6: Error Handling

## Why?
Errors (exceptions) will happen: bad input, missing files, dividing by zero. Good programs handle them instead of crashing.

## `try` / `except`

```python
try:
    number = int("abc")
except ValueError:
    print("That is not a number")
```

Only the code inside `try` is protected. If an error happens, Python jumps to the matching `except`.

## Common exceptions

| Exception | Example cause |
|-----------|---------------|
| `ValueError` | `int("abc")` |
| `TypeError` | `"5" + 3` |
| `ZeroDivisionError` | `10 / 0` |
| `IndexError` | `[1, 2][5]` |
| `KeyError` | `{"a": 1}["b"]` |
| `FileNotFoundError` | `open("missing.txt")` |

## Several `except` blocks, `else`, `finally`

```python
try:
    value = int(input("Number: "))
    result = 10 / value
except ValueError:
    print("Please type a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Result:", result)       # runs only if no error happened
finally:
    print("Done")                  # always runs
```

## Catching the error message

```python
try:
    open("missing.txt")
except FileNotFoundError as e:
    print("Problem:", e)
```

## Catching several types at once

```python
except (ValueError, TypeError):
    ...
```

## Raising your own errors

```python
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age
```

## Custom exceptions

```python
class NegativeNumberError(Exception):
    pass

raise NegativeNumberError("Number must be positive")
```

## Good habits
- Catch the **specific** error you expect. Avoid bare `except:`.
- Keep the `try` block small.
- Do not hide errors silently. Print or log a useful message.

## Lab
Open `labs/lab_06_error_handling.py` and complete the exercises.
