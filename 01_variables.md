# Lesson 1: Variables and Data Types

## The big idea
A **variable** is a name that points to a value. Use `=` to create one.

```python
name = "Asha"
age = 21
height = 1.62
is_student = True
```

## Common data types

| Type | Example | Used for |
|------|---------|----------|
| `str` | `"hello"` | text |
| `int` | `42` | whole numbers |
| `float` | `3.14` | decimal numbers |
| `bool` | `True` / `False` | yes/no answers |
| `NoneType` | `None` | "no value" |

Check a type with `type()`:

```python
print(type(age))        # <class 'int'>
print(type(age).__name__)  # int
```

## Printing and f-strings
An f-string puts variables inside text:

```python
print(f"{name} is {age} years old")
```

## Arithmetic

```python
print(7 + 2)   # 9
print(7 / 2)   # 3.5  (always a float)
print(7 // 2)  # 3    (floor division)
print(7 % 2)   # 1    (remainder)
print(7 ** 2)  # 49   (power)
```

## Converting types

```python
text = "25"
number = int(text)      # 25
price = float("9.99")   # 9.99
label = str(100)        # "100"
```

`input()` always returns text, so convert it if you need a number:

```python
age = int(input("Age? "))
```

## Useful string methods

```python
s = "  hello world  "
print(s.strip())    # "hello world"
print(s.upper())    # "  HELLO WORLD  "
print("hello world".title())  # "Hello World"
```

## Multiple assignment and swapping

```python
a, b = 1, 2
a, b = b, a      # swap, now a = 2, b = 1
```

## Naming rules
- Use letters, digits and underscores. Do not start with a digit.
- Use `snake_case` (`total_price`), not `TotalPrice`.
- Do not use Python keywords such as `if`, `for`, `class`.

## Common mistakes
- `"5" + 3` raises `TypeError`. Convert first: `int("5") + 3`.
- `=` assigns, `==` compares.

## Lab
Open `labs/lab_01_variables.py` and complete the exercises.
