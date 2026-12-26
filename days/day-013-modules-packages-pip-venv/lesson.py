"""Day 13 — Modules, packages, pip & virtual environments.

Run:  python days/day-013-modules-packages-pip-venv/lesson.py

This script installs nothing. The example modules are written to a temporary
folder that is deleted at the end.
"""

import importlib.metadata
import importlib.util
import math
import random
import statistics
import statistics as st                    # the same module under a shorter name
import subprocess
import sys
import tempfile
from collections import Counter
from datetime import date
from pathlib import Path
from statistics import mean, median        # take only these two names

# --- 1. Importing a module ------------------------------------------------------
values = [2, 4, 9]
print("import statistics      :", statistics.mean(values))
print("import statistics as st:", st.median(values))
print("from ... import ...    :", mean(values), median(values))


# --- 2. Useful standard library modules -----------------------------------------
print()
print("math       :", math.sqrt(16), round(math.log(100), 3))
print("statistics :", round(statistics.stdev([12.0, 15.0, 11.0, 18.0]), 2))

random.seed(42)                            # same seed -> same "random" result
print("random     :", random.sample(range(100), 5))

duration = date(2026, 3, 1) - date(2026, 1, 15)
print("datetime   :", duration.days, "days")

labels = ["cat", "dog", "cat", "bird", "cat", "dog"]
print("collections:", Counter(labels).most_common(2))


# --- 3. Writing your own module -------------------------------------------------
# Normally you create cleaning.py in your editor, next to your script. Here we
# write the files from code so that the lesson is self-contained.
CLEANING_CODE = '''
MISSING = ("", "N/A", "null")

def to_float(text):
    """Return text as a float, or None if it is a missing value."""
    if text in MISSING:
        return None
    return float(text)

print("  (cleaning.py is running, __name__ is", repr(__name__) + ")")

if __name__ == "__main__":
    print("  demo:", to_float("3.5"), to_float("N/A"))
'''

REPORT_CODE = '''
def describe(values):
    """Return a one-line summary of a list of numbers."""
    return f"n={len(values)}, min={min(values)}, max={max(values)}"
'''

temp = tempfile.TemporaryDirectory()
folder = Path(temp.name)
(folder / "cleaning.py").write_text(CLEANING_CODE, encoding="utf-8")

# A package is a folder of modules with an __init__.py (which may be empty)
package = folder / "toolkit"
package.mkdir()
(package / "__init__.py").write_text("", encoding="utf-8")
(package / "report.py").write_text(REPORT_CODE, encoding="utf-8")

# Python looks for modules in the folders listed in sys.path. The folder of the
# script you run is included automatically; we add our temporary folder.
sys.path.insert(0, str(folder))

print()
print("importing cleaning:")
import cleaning  # noqa: E402  (imports normally go at the top of the file)

prices = [cleaning.to_float(x) for x in ["19.99", "N/A", "5"]]
print("cleaned prices:", prices)
print("constant from the module:", cleaning.MISSING)

# A second import does not run the file again: Python remembers the module
import cleaning  # noqa: E402, F811

print("second import: nothing printed, the module was already loaded")


# --- 4. if __name__ == "__main__" -----------------------------------------------
# Above, the module was imported, so its demo line did not run. Now we run the
# same file directly, as if you typed "python cleaning.py" in the terminal.
print()
print("running cleaning.py directly:")
result = subprocess.run(
    [sys.executable, str(folder / "cleaning.py")], capture_output=True, text=True
)
print(result.stdout.rstrip())


# --- 5. Packages: folders of modules --------------------------------------------
from toolkit.report import describe  # noqa: E402

print()
print("from toolkit.report import describe ->", describe([3, 8, 5]))


# --- 6. Which packages are installed? -------------------------------------------
# Installing happens in the terminal:  python -m pip install pandas
# From Python you can check whether a package is there, and which version.
print()
# install name -> import name (they are not always the same!)
packages = {"numpy": "numpy", "pandas": "pandas", "scikit-learn": "sklearn"}
for install_name, import_name in packages.items():
    if importlib.util.find_spec(import_name) is None:
        print(f"{install_name:<13} not installed (fine, you need it from Day 16)")
    else:
        print(f"{install_name:<13} {importlib.metadata.version(install_name)}")


# --- 7. Am I in a virtual environment? ------------------------------------------
# Inside a virtual environment, sys.prefix points to the .venv folder while
# sys.base_prefix still points to the original Python installation.
print()
print("Python version:", sys.version.split()[0])
print("virtual environment active?", sys.prefix != sys.base_prefix)


# --- 8. requirements.txt --------------------------------------------------------
# This file is in days/<folder>/, so the repository root is two levels above it
requirements = Path(__file__).resolve().parents[2] / "requirements.txt"
names = requirements.read_text(encoding="utf-8").split()
print("this repository needs:", ", ".join(names))


# --- 9. When an import fails ----------------------------------------------------
print()
try:
    import pandaz  # noqa: F401  (a typo on purpose)
except ModuleNotFoundError as err:
    print("ModuleNotFoundError:", err)
    print("-> check the spelling, the installation, and the active environment")

sys.path.remove(str(folder))
temp.cleanup()                             # delete the temporary folder
