"""Solution 5: File Handling

Run:
    python solutions/solution_05_file_handling.py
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


def write_lines(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()


def count_words(path):
    with open(path, encoding="utf-8") as f:
        return len(f.read().split())


def append_line(path, line):
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


SCRATCH = Path(__file__).parent / "_solution_scratch.txt"
SCRATCH_JSON = Path(__file__).parent / "_solution_scratch.json"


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
