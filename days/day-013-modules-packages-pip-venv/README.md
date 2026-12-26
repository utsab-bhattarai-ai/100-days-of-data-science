# Day 13 — Modules, packages, `pip` & virtual environments

**Phase 1: Python Fundamentals** · Level: beginner

## Why this matters for data science
Nobody does data science with plain Python alone. NumPy, pandas and scikit-learn are all **packages**: code that other people wrote and you import.
Today you learn how importing works, how to split your own code into reusable files, and how to install libraries so that your project still runs next year, or on a colleague's computer.

## 1. Importing a module
A **module** is simply a `.py` file whose code you can use from another file. Python comes with many of them, the *standard library*.
```python
import statistics                    # use it as statistics.mean(...)
import statistics as st              # shorter name (an alias)
from statistics import mean, median  # take only these names

statistics.mean([2, 4, 9])   # 5
st.median([2, 4, 9])         # 4
mean([2, 4, 9])              # 5
```
Data science has fixed aliases that everybody uses: `import numpy as np`, `import pandas as pd`.

Avoid `from module import *`. It brings in every name at once and can silently replace your own variables.

## 2. Useful standard library modules

| Module | Example | Good for |
|--------|---------|----------|
| `math` | `math.sqrt(16)` | mathematical functions |
| `statistics` | `statistics.stdev(values)` | mean, median, spread |
| `random` | `random.sample(rows, 5)` | sampling, simulations |
| `datetime` | `date(2026, 3, 1) - date(2026, 1, 15)` | dates and durations |
| `collections` | `Counter(labels).most_common(3)` | counting categories |

These need no installation. You already used three others: `csv`, `json` and `pathlib` (Day 12).

## 3. Writing your own module
Put functions you use often in their own file:
```python
# cleaning.py
MISSING = ("", "N/A", "null")

def to_float(text):
    """Return text as a float, or None if it is a missing value."""
    if text in MISSING:
        return None
    return float(text)
```
Then import it from another file in the **same folder**, without the `.py`:
```python
# analysis.py
import cleaning

cleaning.to_float("3.5")   # 3.5
```
Don't name your file after a module you want to use. If your script is called `random.py`, `import random` finds *your* file instead of the real one.

## 4. `if __name__ == "__main__":`
Importing a module **runs the whole file**. To keep test or demo code from running on import, protect it:
```python
# cleaning.py, at the bottom
if __name__ == "__main__":
    print(to_float("3.5"))     # only when you run: python cleaning.py
```
`__name__` is `"__main__"` when the file is run directly, and the module's name (`"cleaning"`) when it is imported.

## 5. Packages: folders of modules
```text
toolkit/
├── __init__.py      # marks the folder as a package (may be empty)
├── cleaning.py
└── report.py
```
```python
from toolkit.cleaning import to_float
from toolkit import report
```
The dot goes one level deeper. This is the same thing you will write later for `from sklearn.linear_model import LinearRegression`.

## 6. Installing packages with `pip`
`pip` downloads packages from [PyPI](https://pypi.org/). Run these in the **terminal**, not inside a Python script:
```bash
python -m pip install pandas            # latest version
python -m pip install "pandas==2.2.3"   # one exact version
python -m pip list                      # what is installed?
python -m pip show pandas               # details of one package
```
`python -m pip` makes sure you install into the same Python that you run. Check the spelling before you install: anyone can publish on PyPI, and some packages imitate popular names.

The install name and the import name can differ: you install `scikit-learn` but write `import sklearn`.

## 7. Virtual environments
Project A needs an old pandas, project B the newest one. A **virtual environment** gives each project its own private set of packages.
```bash
python -m venv .venv               # create it (once per project)

.venv\Scripts\Activate.ps1         # activate: Windows PowerShell
source .venv/bin/activate          # activate: macOS / Linux

deactivate                         # leave it again
```
While it is active, your prompt shows `(.venv)` and `pip install` only affects this project. Don't commit the `.venv` folder to Git; it is large and easy to recreate. This repository already ignores it in `.gitignore`.

## 8. Sharing your setup with `requirements.txt`
Instead of the environment itself, you share a list of its packages:
```bash
python -m pip install -r requirements.txt    # install everything in the list
python -m pip freeze > requirements.txt      # OVERWRITES it with exact versions
```
Exact versions (`pandas==2.2.3`) make results reproducible. This repository has a [requirements.txt](../../requirements.txt) too, and you will need it from Day 16.

## 9. When an import fails
```text
ModuleNotFoundError: No module named 'pandas'
```
Check in this order:
1. Is the name spelled correctly?
2. Is the package installed? (`python -m pip show pandas`)
3. Is the right virtual environment active?

## Key takeaways
- A module is a `.py` file; a package is a folder of modules.
- `import x`, `import x as y` and `from x import name` are the three ways to import.
- Importing runs the file, so put demo code under `if __name__ == "__main__":`.
- Install with `python -m pip install name` in the terminal.
- Use one virtual environment per project, and share `requirements.txt` instead of `.venv`.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.

Extra: create a `.venv` in this repository, activate it, and run `python -m pip install -r requirements.txt`. Then you are ready for Day 16.
