"""Day 13 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-013-modules-packages-pip-venv/exercises.py

Everything here uses the standard library, so you don't need to install
anything.
"""

import importlib
import sys
import tempfile
from pathlib import Path

# Exercise 1: Import `statistics` with the alias `st`, and import only `ceil`
#   from `math`. Print the mean and the median of `prices`, and how many pages
#   you need to show 47 rows with 10 rows per page (ceil rounds up).
#   Expected:
#   mean: 15.0
#   median: 12.5
#   pages: 5
prices = [12.5, 8.0, 15.5, 9.0, 30.0]
# TODO

# Exercise 2: Use `Counter` from `collections` to print the most common
#   category and its count. Then use `date` from `datetime` to print how many
#   days lie between `start` (2026-01-15) and `end` (2026-03-01).
#   Expected:
#   most common: ('food', 3)
#   days: 45
categories = ["food", "travel", "food", "rent", "food", "travel"]
# TODO

# Exercise 3: Write your own module. Put the code for conversions.py into the
#   string below:
#   a) a function `to_celsius(f)` that returns (f - 32) * 5 / 9,
#   b) a line print("testing conversions") that runs ONLY when the file is run
#      directly, not when it is imported.
#   The next lines save it as a file that Python can import. After them, import
#   the module with the alias `conv` and print to_celsius(212).
#   Expected (and "testing conversions" must NOT appear):
#   100.0
CONVERSIONS_CODE = '''
# TODO: write the module here
'''
temp = tempfile.TemporaryDirectory()
folder = Path(temp.name)
(folder / "conversions.py").write_text(CONVERSIONS_CODE, encoding="utf-8")
sys.path.insert(0, str(folder))    # let Python search this folder for modules
importlib.invalidate_caches()      # make sure Python notices the new file
# TODO

# Exercise 4: Write a function `can_import(name)` that returns True if the
#   module can be imported and False if it raises ModuleNotFoundError.
#   Hint: importlib.import_module("json") does the same as `import json`, but
#   takes the name as a string.
#   Expected:
#   json True
#   statistics True
#   pandaz False
names = ["json", "statistics", "pandaz"]
# TODO

# Exercise 5 (challenge): Write a small requirements checker.
#   a) Write `parse_requirements(text)` that returns a dictionary
#      {package: version}. Skip empty lines and comments (lines starting with
#      "#"). If a line has no "==", use None as the version (any version is ok).
#   b) For each package compare the needed version with `installed` and print
#      "ok", "missing" or "wrong version (have ..., need ...)".
#   c) Print the pip command that fixes all problems at once, or
#      "nothing to install" if there are none.
#   Expected:
#   numpy: ok
#   pandas: wrong version (have 2.1.0, need 2.2.3)
#   seaborn: missing
#   scipy: ok
#   python -m pip install pandas==2.2.3 seaborn
requirements_text = """
# core libraries
numpy==2.1.0
pandas==2.2.3

# plotting and statistics
seaborn
scipy
"""
installed = {"numpy": "2.1.0", "pandas": "2.1.0", "scipy": "1.14.1"}
# TODO

sys.path.remove(str(folder))
temp.cleanup()   # keep this as the last line: it deletes the temporary folder
