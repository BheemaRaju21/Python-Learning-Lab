# Lesson 5: File Handling

## Why files?
Variables disappear when your program ends. Files keep data on disk.

## The safe way: `with open(...)`
`with` closes the file for you, even if an error happens.

```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Hello\n")
    f.write("Second line\n")
```

## File modes

| Mode | Meaning |
|------|---------|
| `"r"` | read (default). File must exist |
| `"w"` | write. Creates the file or **erases** the old content |
| `"a"` | append. Adds to the end |

## Reading

```python
with open("notes.txt", encoding="utf-8") as f:
    whole = f.read()          # one big string

with open("notes.txt", encoding="utf-8") as f:
    for line in f:            # one line at a time
        print(line.strip())   # strip() removes the \n

with open("notes.txt", encoding="utf-8") as f:
    lines = f.read().splitlines()   # list of lines without \n
```

## Writing many lines

```python
lines = ["apple", "banana"]
with open("fruits.txt", "w", encoding="utf-8") as f:
    for line in lines:
        f.write(line + "\n")
```

## Appending

```python
with open("fruits.txt", "a", encoding="utf-8") as f:
    f.write("mango\n")
```

## Paths with `pathlib`

```python
from pathlib import Path

p = Path("data") / "scores.txt"
print(p.exists())
print(p.suffix)       # .txt
```

## JSON: save structured data

```python
import json

data = {"name": "Asha", "skills": ["SQL", "Python"]}

with open("profile.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

with open("profile.json", encoding="utf-8") as f:
    loaded = json.load(f)
```

## CSV (short preview)

```python
import csv
with open("scores.csv", newline="", encoding="utf-8") as f:
    for row in csv.reader(f):
        print(row)
```

## Common mistakes
- Using `"w"` when you meant `"a"` (this deletes the old content).
- Forgetting `\n` when writing lines.
- Opening a file that does not exist in `"r"` mode raises `FileNotFoundError` (see Lesson 6).

## Lab
Open `labs/lab_05_file_handling.py` and complete the exercises.
