"""Lab 5: File Handling

Replace each `pass` with your code, then run:
    python labs/lab_05_file_handling.py

The checks create temporary files next to this script and delete them at the end.
"""
import json
from pathlib import Path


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
def write_lines(path, lines):
    """Write each string in `lines` to the file, one per line (overwrite the file)."""
    pass


# Exercise 2
def read_lines(path):
    """Return the file's lines as a list of strings without the trailing newline."""
    pass


# Exercise 3
def count_words(path):
    """Return the total number of words in the file."""
    pass


# Exercise 4
def append_line(path, line):
    """Add one line to the end of the file without erasing what is there."""
    pass


# Exercise 5
def save_json(path, data):
    """Save a dict/list to the file as JSON."""
    pass


def load_json(path):
    """Load and return the JSON data from the file."""
    pass


# Scenarios used by the checks
SCRATCH = Path(__file__).parent / "_lab_scratch.txt"
SCRATCH_JSON = Path(__file__).parent / "_lab_scratch.json"


def scenario_write_read():
    write_lines(SCRATCH, ["a b", "c"])
    return read_lines(SCRATCH)


def scenario_count_words():
    write_lines(SCRATCH, ["a b", "c"])
    return count_words(SCRATCH)


def scenario_append():
    write_lines(SCRATCH, ["first"])
    append_line(SCRATCH, "second")
    return read_lines(SCRATCH)


def scenario_json():
    data = {"name": "Asha", "skills": ["SQL", "Python"]}
    save_json(SCRATCH_JSON, data)
    return load_json(SCRATCH_JSON)


if __name__ == "__main__":
    try:
        check("1+2. write_lines then read_lines", scenario_write_read, ["a b", "c"])
        check("3. count_words", scenario_count_words, 3)
        check("4. append_line", scenario_append, ["first", "second"])
        check("5. save_json / load_json", scenario_json,
              {"name": "Asha", "skills": ["SQL", "Python"]})
    finally:
        for p in (SCRATCH, SCRATCH_JSON):
            if p.exists():
                p.unlink()
