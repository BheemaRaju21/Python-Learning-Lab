# Python Learning Lab

Beginner-friendly Python course material: six lessons, each with simple notes, worked examples, and a hands-on lab (with solutions), the way a classroom session runs.

## Topics

| # | Topic | Notes | Lab | Solution |
|---|-------|-------|-----|----------|
| 1 | Variables and data types | `lessons/01_variables.md` | `labs/lab_01_variables.py` | `solutions/solution_01_variables.py` |
| 2 | Loops | `lessons/02_loops.md` | `labs/lab_02_loops.py` | `solutions/solution_02_loops.py` |
| 3 | Functions | `lessons/03_functions.md` | `labs/lab_03_functions.py` | `solutions/solution_03_functions.py` |
| 4 | Object-oriented programming | `lessons/04_oop.md` | `labs/lab_04_oop.py` | `solutions/solution_04_oop.py` |
| 5 | File handling | `lessons/05_file_handling.md` | `labs/lab_05_file_handling.py` | `solutions/solution_05_file_handling.py` |
| 6 | Error handling | `lessons/06_error_handling.md` | `labs/lab_06_error_handling.py` | `solutions/solution_06_error_handling.py` |

## Requirements

Python 3.8 or newer. No extra packages are needed.

## How to run

```bash
cd python-learning-lab

# 1. Read a lesson (open lessons/01_variables.md in any editor or on GitHub)

# 2. Open the lab, replace each `pass` with your code, then run it
python labs/lab_01_variables.py

# 3. Stuck? Compare with the solution
python solutions/solution_01_variables.py
```

On Windows, use `python` or `py` instead of `python3`. On macOS and Linux, use `python3` if `python` is not found.

The lab prints `PASS` or `FAIL` for each exercise. Unfinished exercises show `FAIL` until you complete them. Run the lab again after every change.

## Web frontend (optional)

Prefer a browser to the terminal? Start the built-in web app (no installs, standard library only):

```bash
python server.py
```

Then open http://localhost:8000 (it usually opens by itself). You can read each lesson, edit the lab code in the page, click **Run** to see PASS/FAIL, **Save to file** to keep your work in `labs/`, and view the solution. Press `Ctrl+C` in the terminal to stop it.

Notes: the server only accepts connections from your own computer, and the lesson text uses an online library for formatting (if you are offline, the lesson still shows, as plain text).

## Flowchart

`how_to_run_flowchart.svg` shows the steps visually. Open it in any browser.

```mermaid
flowchart TD
    A[Unzip and open terminal in folder] --> B[Option A: python labs/lab_01_variables.py]
    A --> C[Option B: python server.py then open localhost:8000]
    B --> D[Fix the TODOs, rerun until PASS]
    C --> D
    D --> E[Stuck? Open the solutions folder]
```

## How a session works

1. Read the lesson (10 to 15 minutes).
2. Type the examples yourself in a Python shell or a scratch file. Do not just read them.
3. Do the lab exercises in order.
4. Check the solution only after you have tried each exercise.
5. Change the examples and break them on purpose. Reading the error messages is part of learning.
