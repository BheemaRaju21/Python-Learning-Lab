# Lesson 2: Loops

## Why loops?
A loop repeats code so you do not have to write it many times.

## `for` loop
Use it when you know what to loop over.

```python
for i in range(5):
    print(i)          # 0 1 2 3 4

for fruit in ["apple", "banana", "mango"]:
    print(fruit)
```

`range(start, stop, step)`:

```python
range(1, 6)       # 1 2 3 4 5
range(0, 10, 2)   # 0 2 4 6 8
```

## `while` loop
Use it when you repeat until a condition changes.

```python
count = 3
while count > 0:
    print(count)
    count -= 1
```

Make sure something inside the loop changes the condition, or it never ends.

## `break` and `continue`

```python
for n in [1, 2, 3, 4, 5]:
    if n == 4:
        break          # stop the loop completely
    if n % 2 == 0:
        continue       # skip to the next item
    print(n)           # prints 1, 3
```

## Accumulator pattern
Start with an empty value and build it up:

```python
total = 0
for n in [10, 20, 30]:
    total += n
print(total)  # 60
```

## Looping with index: `enumerate`

```python
for i, name in enumerate(["Asha", "Ravi"], start=1):
    print(i, name)
```

## Nested loops

```python
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end=" ")
    print()
```

## List comprehension (shortcut)

```python
squares = [n * n for n in range(1, 6)]   # [1, 4, 9, 16, 25]
```

## Common mistakes
- Off-by-one: `range(5)` ends at 4, not 5.
- Forgetting to update the variable in a `while` loop (infinite loop). Press `Ctrl+C` to stop.

## Lab
Open `labs/lab_02_loops.py` and complete the exercises.
