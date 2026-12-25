"""Day 12 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-012-files-csv-json/exercises.py

Write all your files into `folder` (for example: folder / "log.txt"). It is a
temporary folder that Python deletes when the script ends.
"""

import csv
import json
import tempfile
from pathlib import Path

temp = tempfile.TemporaryDirectory()
folder = Path(temp.name)

# Exercise 1: Write each item of `steps` on its own line in folder / "log.txt".
#   Then open the file again in append mode and add the line "done". Finally
#   read it line by line and print every line with its number.
#   Expected:
#   1 load data
#   2 clean data
#   3 done
steps = ["load data", "clean data"]
# TODO

# Exercise 2: The file weather.csv is created for you below. Read it with
#   csv.DictReader, convert the temperatures to float, and print the average
#   (1 decimal) and the city with the highest temperature.
#   Expected:
#   average: 21.3
#   warmest: Osaka
weather_path = folder / "weather.csv"
weather_path.write_text(
    "city,temp\nKathmandu,18.5\nOsaka,24.0\nPokhara,21.3\n", encoding="utf-8"
)
# TODO

# Exercise 3: Save `experiment` to folder / "experiment.json" with indent=2,
#   load it back into a new variable, and print the best score and the number
#   of features from the LOADED data.
#   Expected:
#   best score: 0.86
#   features: 3
experiment = {"features": ["age", "income", "city"], "scores": [0.81, 0.86, 0.79]}
# TODO

# Exercise 4: Write a function `read_rows(path)` that returns the rows of a CSV
#   file as a list of dictionaries, or an empty list if the file doesn't exist
#   (catch FileNotFoundError). Print the number of rows for weather_path and
#   for folder / "nothing.csv".
#   Expected:
#   3
#   0
# TODO

# Exercise 5 (challenge): Build a small CSV -> JSON pipeline.
#   a) Read orders.csv (created below). For each row compute price * qty.
#      Skip rows where the conversion raises ValueError and count them.
#   b) Add up the revenue per category in a dictionary.
#   c) Write the totals to folder / "report.csv" with the columns
#      category,revenue, sorted from highest to lowest revenue.
#   d) Write {"rows_used": ..., "rows_skipped": ..., "revenue": {...}} to
#      folder / "report.json" and print the content of both files.
#   Expected report.csv:
#   category,revenue
#   kitchen,31.25
#   stationery,23.5
#   Expected in report.json: rows_used 4, rows_skipped 2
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
# TODO

temp.cleanup()   # keep this as the last line: it deletes the temporary folder
