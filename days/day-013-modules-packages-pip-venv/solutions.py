"""Day 13 — Solutions.

Run:  python days/day-013-modules-packages-pip-venv/solutions.py
"""

import importlib
import statistics as st
import sys
import tempfile
from collections import Counter
from datetime import date
from math import ceil
from pathlib import Path

# Exercise 1 (the imports are at the top of the file, where they belong)
prices = [12.5, 8.0, 15.5, 9.0, 30.0]
print("mean:", st.mean(prices))         # 15.0
print("median:", st.median(prices))     # 12.5
print("pages:", ceil(47 / 10))          # 5


# Exercise 2
categories = ["food", "travel", "food", "rent", "food", "travel"]
print("most common:", Counter(categories).most_common(1)[0])   # ('food', 3)

start = date(2026, 1, 15)
end = date(2026, 3, 1)
print("days:", (end - start).days)      # 45


# Exercise 3
CONVERSIONS_CODE = '''
def to_celsius(f):
    """Convert degrees Fahrenheit to degrees Celsius."""
    return (f - 32) * 5 / 9


if __name__ == "__main__":
    print("testing conversions")
'''
temp = tempfile.TemporaryDirectory()
folder = Path(temp.name)
(folder / "conversions.py").write_text(CONVERSIONS_CODE, encoding="utf-8")
sys.path.insert(0, str(folder))    # let Python search this folder for modules
importlib.invalidate_caches()      # make sure Python notices the new file

import conversions as conv  # noqa: E402  (the file only exists from here on)

print(conv.to_celsius(212))             # 100.0


# Exercise 4
def can_import(name):
    """Return True if the module `name` can be imported."""
    try:
        importlib.import_module(name)
    except ModuleNotFoundError:
        return False
    return True


names = ["json", "statistics", "pandaz"]
for name in names:
    print(name, can_import(name))


# Exercise 5 (challenge)
requirements_text = """
# core libraries
numpy==2.1.0
pandas==2.2.3

# plotting and statistics
seaborn
scipy
"""
installed = {"numpy": "2.1.0", "pandas": "2.1.0", "scipy": "1.14.1"}


# a) one dictionary entry per package
def parse_requirements(text):
    """Return {package: version}; the version is None if none is given."""
    needed = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "==" in line:
            name, version = line.split("==")
            needed[name] = version
        else:
            needed[line] = None
    return needed


# b) compare with what is installed, and collect what pip has to install
to_install = []
for name, version in parse_requirements(requirements_text).items():
    if name not in installed:
        print(f"{name}: missing")
    elif version is not None and installed[name] != version:
        print(f"{name}: wrong version (have {installed[name]}, need {version})")
    else:
        print(f"{name}: ok")
        continue                        # nothing to install for this one
    to_install.append(name if version is None else f"{name}=={version}")

# c) one command that fixes everything
if to_install:
    print("python -m pip install", " ".join(to_install))
else:
    print("nothing to install")

sys.path.remove(str(folder))
temp.cleanup()   # delete the temporary folder
