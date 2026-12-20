# Lesson 3: Functions

## Why functions?
A function is a named, reusable block of code. Write it once, use it many times.

```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Asha"))   # Hello, Asha!
```

## Parts of a function
- `def` starts the definition
- `name` and `(parameters)` come next
- the indented body is the code that runs
- `return` sends a value back (without it, the function returns `None`)

## Parameters and arguments

```python
def power(base, exponent=2):    # exponent has a default value
    return base ** exponent

power(3)          # 9
power(3, 3)       # 27
power(exponent=3, base=2)   # 8  (keyword arguments)
```

## Returning more than one value

```python
def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([4, 1, 9])
```

## `*args`: any number of arguments

```python
def total(*numbers):
    return sum(numbers)

total(1, 2, 3)   # 6
```

## Functions are values
You can pass a function to another function:

```python
def apply_twice(func, x):
    return func(func(x))

apply_twice(lambda n: n + 3, 10)   # 16
```

`lambda` is a small one-line function.

## Scope
Variables created inside a function exist only inside it.

```python
def f():
    x = 5      # local
f()
# print(x)    # NameError
```

## Recursion
A function that calls itself. It needs a **base case** to stop.

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

## Docstrings
Describe what a function does:

```python
def square(n):
    """Return n multiplied by itself."""
    return n * n
```

## Common mistakes
- Using `print` instead of `return` (the caller gets `None`).
- Forgetting the base case in recursion.
- Using a list as a default value (`def f(x=[])`). Use `None` instead.

## Lab
Open `labs/lab_03_functions.py` and complete the exercises.
