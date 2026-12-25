"""Day 12 — Solutions.

Run:  python days/day-012-files-csv-json/solutions.py
"""

import csv
import json
import tempfile
from pathlib import Path

temp = tempfile.TemporaryDirectory()
folder = Path(temp.name)

# Exercise 1
steps = ["load data", "clean data"]
log_path = folder / "log.txt"

with open(log_path, "w", encoding="utf-8") as f:
    for step in steps:
        f.write(step + "\n")

with open(log_path, "a", encoding="utf-8") as f:
    f.write("done\n")

with open(log_path, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())


# Exercise 2
weather_path = folder / "weather.csv"
weather_path.write_text(
    "city,temp\nKathmandu,18.5\nOsaka,24.0\nPokhara,21.3\n", encoding="utf-8"
)

with open(weather_path, newline="", encoding="utf-8") as f:
    temp_of = {row["city"]: float(row["temp"]) for row in csv.DictReader(f)}

print("average:", round(sum(temp_of.values()) / len(temp_of), 1))   # 21.3
print("warmest:", max(temp_of, key=temp_of.get))                    # Osaka


# Exercise 3
experiment = {"features": ["age", "income", "city"], "scores": [0.81, 0.86, 0.79]}
experiment_path = folder / "experiment.json"

with open(experiment_path, "w", encoding="utf-8") as f:
    json.dump(experiment, f, indent=2)

with open(experiment_path, encoding="utf-8") as f:
    loaded = json.load(f)

print("best score:", max(loaded["scores"]))     # 0.86
print("features:", len(loaded["features"]))     # 3


# Exercise 4
def read_rows(path):
    """Return the rows of a CSV file as dicts, or [] if it doesn't exist."""
    try:
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


print(len(read_rows(weather_path)))             # 3
print(len(read_rows(folder / "nothing.csv")))   # 0


# Exercise 5 (challenge)
orders_path = folder / "orders.csv"
orders_path.write_text(
    "category,item,price,qty\n"
    "stationery,pen,1.50,10\n"
    'stationery,"notebook, large",4.25,2\n'
    "kitchen,mug,6.25,4\n"
    "kitchen,plate,n/a,3\n"
    "kitchen,spoon,1.25,5\n"
    "stationery,ruler,2.00,\n",
    encoding="utf-8",
)

# a) + b) convert each row, skip the bad ones, add up revenue per category
revenue = {}
used = skipped = 0
for row in read_rows(orders_path):
    try:
        amount = float(row["price"]) * int(row["qty"])
    except ValueError:                          # "n/a" or an empty quantity
        skipped += 1
    else:
        used += 1
        revenue[row["category"]] = revenue.get(row["category"], 0) + amount

# c) sort by revenue, highest first, and write a CSV
# (tuples sort by their first item, so put the revenue first)
ranked = sorted([(r, c) for c, r in revenue.items()], reverse=True)
report_csv = folder / "report.csv"
with open(report_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["category", "revenue"])
    writer.writeheader()
    writer.writerows({"category": c, "revenue": r} for r, c in ranked)

# d) write the JSON report and show both files
report = {"rows_used": used, "rows_skipped": skipped, "revenue": revenue}
report_json = folder / "report.json"
with open(report_json, "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)

print(report_csv.read_text(encoding="utf-8"))
print(report_json.read_text(encoding="utf-8"))

temp.cleanup()   # delete the temporary folder
