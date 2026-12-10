# Day 1 — Setup, `print`, Variables & Basic Data Types

**Phase 1: Python Fundamentals** · Level: absolute beginner

## Why this matters for data science
Every dataset is just a big collection of values: numbers, text, true/false flags and missing entries.
Before you can analyze millions of rows with Pandas, you need to know what a single value is and how Python stores it.

## 1. Setup
1. Install Python 3.10+ from [python.org](https://www.python.org/downloads/) (tick **"Add Python to PATH"** on Windows).
2. Install [VS Code](https://code.visualstudio.com/) and its **Python** extension.
3. Check it works in a terminal:
   ```bash
   python --version
   ```
4. Run today's demo from the repository root:
   ```bash
   python days/day-001-setup-variables-data-types/lesson.py
   ```

## 2. `print()` — showing output
```python
print("Hello, Data Science!")
print("Rows:", 150, "Columns:", 5)   # print can take several values
```

## 3. Variables — named boxes for values
A variable is a name that points to a value. You create one with `=`.
```python
dataset_name = "iris"
num_rows = 150
```
Naming rules: letters, digits and `_` only; cannot start with a digit; case-sensitive (`age` ≠ `Age`).
Convention in Python is **snake_case**: `average_price`, not `AveragePrice`.

## 4. The basic data types

| Type | Example | Used in data science for |
|------|---------|--------------------------|
| `int` | `42` | counts, IDs, ages |
| `float` | `3.14` | measurements, prices, probabilities |
| `str` | `"Kathmandu"` | names, categories, free text |
| `bool` | `True` / `False` | flags, filters (is the customer active?) |
| `NoneType` | `None` | a missing value |

Use `type()` to check any value's type:
```python
type(3.14)   # <class 'float'>
```

## 5. Converting between types
```python
int("25")       # 25
float("3.5")    # 3.5
str(100)        # "100"
bool(0)         # False — 0, "", None are "falsy"
```
Data from files almost always arrives as **text**, so converting is something you will do constantly.

## Key takeaways
- `print()` displays values; variables store them.
- The five basic types are `int`, `float`, `str`, `bool` and `None`.
- `type()` tells you what you are dealing with; `int()`, `float()`, `str()` convert.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
