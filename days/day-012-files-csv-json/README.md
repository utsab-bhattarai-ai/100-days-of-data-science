# Day 12 — Reading & writing files, CSV & JSON

**Phase 1: Python Fundamentals** · Level: beginner

## Why this matters for data science
So far your data lived inside the script. Real data arrives as files, and results need to be saved so that you, or someone else, can use them later.
Two formats cover most small datasets: **CSV** for tables and **JSON** for nested records, such as the responses of web APIs. Later pandas will load a CSV in one line, but knowing what is inside the file helps you fix it when that one line fails.

## 1. Paths with `pathlib`
```python
from pathlib import Path

folder = Path("data")
path = folder / "notes.txt"     # join parts with /
path.name                       # 'notes.txt'
path.suffix                     # '.txt'
path.exists()                   # True or False
```
A relative path like `data/notes.txt` is looked up from the folder you *run* Python in, not from the folder the script is in. To point next to the script, use `Path(__file__).parent / "notes.txt"`.

## 2. Writing and reading text
```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("first line\n")      # you add the \n yourself
    f.write("second line\n")

with open("notes.txt", encoding="utf-8") as f:
    text = f.read()              # the whole file as one string
```
`with` closes the file automatically, even if an error happens inside the block. Always pass `encoding="utf-8"` so that names like "José" survive on every computer.

| Mode | Meaning |
|------|---------|
| `"r"` | read (the default); the file must exist |
| `"w"` | write; **erases** an existing file first |
| `"a"` | append to the end |
| `"x"` | create; fails if the file already exists |

## 3. Reading line by line
```python
with open("notes.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())      # strip() removes the trailing \n
```
This keeps only one line in memory at a time, so it works for very large files too.

## 4. Reading CSV with `csv.DictReader`
A CSV file is plain text: one row per line, values separated by commas, usually with a header row.
```python
import csv

with open("sales.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

rows[0]      # {'product': 'pen', 'price': '1.50', 'qty': '10'}
```
Each row becomes a dictionary (Day 6) with the header names as keys. **Every value is a string**, so convert the numbers yourself:
```python
revenue = sum(float(r["price"]) * int(r["qty"]) for r in rows)
```
Why not just use `line.split(",")`? Because a quoted value such as `"notebook, large"` contains a comma. The `csv` module handles that correctly.

## 5. Writing CSV with `csv.DictWriter`
```python
summary = [{"product": "pen", "revenue": 15.0}, {"product": "mug", "revenue": 25.0}]

with open("summary.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["product", "revenue"])
    writer.writeheader()
    writer.writerows(summary)
```
Pass `newline=""` when you open a CSV file. Without it you get blank lines between the rows on Windows.

## 6. JSON: nested data
```python
import json

config = {"model": "baseline", "features": ["age", "income"], "shuffle": True, "seed": None}

with open("config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2)       # Python -> file

with open("config.json", encoding="utf-8") as f:
    loaded = json.load(f)                # file -> Python
```
Unlike CSV, JSON keeps numbers, booleans, lists and dictionaries. `True` is stored as `true` and `None` as `null`. For strings instead of files, use `json.dumps(obj)` and `json.loads(text)` (the **s** stands for "string").

Two surprises: tuples come back as lists, and dictionary keys always come back as strings.

## 7. When files go wrong
```python
def load_json(path):
    """Return the parsed file, or None if it is missing or broken."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("no such file:", path)
    except json.JSONDecodeError as err:
        print("not valid JSON:", err)
    return None
```
This is yesterday's error handling at work: catch the two problems you expect, and let anything else crash loudly.

## Key takeaways
- Open files using `with open(path, mode, encoding="utf-8") as f:` so they are always closed.
- `"w"` erases the old content; `"a"` adds to the end.
- `csv.DictReader` gives one dictionary per row, and every value is a string.
- Open CSV files with `newline=""`, and don't parse them with `split(",")`.
- `json.dump` / `json.load` work with files; `json.dumps` / `json.loads` work with strings.
- Use CSV for flat tables and JSON for nested data or settings.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
