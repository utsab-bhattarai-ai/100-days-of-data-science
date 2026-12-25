"""Day 12 — Reading & writing files, CSV & JSON.

Run:  python days/day-012-files-csv-json/lesson.py

All files are written to a temporary folder that is deleted at the end, so
running this lesson leaves nothing behind on your computer.
"""

import csv
import json
import tempfile
from pathlib import Path

# A temporary folder to play in. In your own projects you would use a normal
# folder instead, for example: folder = Path("data")
temp = tempfile.TemporaryDirectory()
folder = Path(temp.name)

# --- 1. Paths with pathlib ------------------------------------------------------
notes_path = folder / "notes.txt"          # join parts with /
print("name  :", notes_path.name)
print("suffix:", notes_path.suffix)
print("exists:", notes_path.exists())      # False: we haven't written it yet
print("this script is called:", Path(__file__).name)


# --- 2. Writing and reading text ------------------------------------------------
with open(notes_path, "w", encoding="utf-8") as f:    # "w" creates or erases
    f.write("first line\n")                           # you add the \n yourself
    f.write("second line\n")

with open(notes_path, "a", encoding="utf-8") as f:    # "a" adds to the end
    f.write("third line\n")

with open(notes_path, encoding="utf-8") as f:         # default mode is "r"
    text = f.read()                                   # one single string

print()
print("whole file as a string:", repr(text))
print("exists now:", notes_path.exists())

try:
    open(notes_path, "x", encoding="utf-8")           # "x" refuses to overwrite
except FileExistsError:
    print('mode "x": the file already exists, nothing was changed')


# --- 3. Reading line by line ----------------------------------------------------
print()
with open(notes_path, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())                   # strip() removes the \n


# --- 4. Reading CSV with csv.DictReader -----------------------------------------
# First create a small CSV file, exactly as it would look in a text editor.
# Note the quotes around the value that contains a comma.
sales_path = folder / "sales.csv"
with open(sales_path, "w", encoding="utf-8") as f:
    f.write("product,price,qty\n")
    f.write("pen,1.50,10\n")
    f.write('"notebook, large",4.25,4\n')
    f.write("mug,6.25,4\n")

with open(sales_path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))                    # one dict per row

print()
print("first row:", rows[0])
print("type of price:", type(rows[0]["price"]))       # str! convert it yourself
revenue = sum(float(r["price"]) * int(r["qty"]) for r in rows)
print("total revenue:", revenue)

# Why not split(",")? The comma inside the quotes breaks it:
line = '"notebook, large",4.25,4'
print("split(',')  :", line.split(","))               # 4 parts, wrong
print("csv module  :", list(rows[1].values()))        # 3 parts, right


# --- 5. Writing CSV with csv.DictWriter -----------------------------------------
summary = [
    {"product": r["product"], "revenue": float(r["price"]) * int(r["qty"])}
    for r in rows
]
summary_path = folder / "summary.csv"
with open(summary_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["product", "revenue"])
    writer.writeheader()
    writer.writerows(summary)

print()
print("summary.csv contains:")
print(summary_path.read_text(encoding="utf-8"))       # pathlib shortcut to read


# --- 6. JSON: nested data -------------------------------------------------------
config = {
    "model": "baseline",
    "features": ["age", "income"],
    "shuffle": True,
    "seed": None,
}
config_path = folder / "config.json"
with open(config_path, "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2)                    # Python -> file

print("config.json contains:")
print(config_path.read_text(encoding="utf-8"))        # note true and null

with open(config_path, encoding="utf-8") as f:
    loaded = json.load(f)                             # file -> Python
print("same data after loading?", loaded == config)

# dumps / loads work with strings, which is how web APIs send data
reply = '{"city": "Kathmandu", "temps": [18.5, 21.0]}'
data = json.loads(reply)
print("max temp in", data["city"], "is", max(data["temps"]))

# Two surprises: tuples become lists, and keys become strings
print("round trip:", {1: (10, 20)}, "->", json.loads(json.dumps({1: (10, 20)})))


# --- 7. When files go wrong -----------------------------------------------------
def load_json(path):
    """Return the parsed file, or None if it is missing or broken."""
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("no such file:", Path(path).name)
    except json.JSONDecodeError as err:
        print("not valid JSON:", err)
    return None


broken_path = folder / "broken.json"
broken_path.write_text('{"model": "baseline",', encoding="utf-8")   # cut off

print()
print("good file   ->", load_json(config_path))
print("missing file->", load_json(folder / "missing.json"))
print("broken file ->", load_json(broken_path))

temp.cleanup()                                        # delete the temp folder
