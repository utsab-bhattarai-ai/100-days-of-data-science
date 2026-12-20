"""Day 9 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-009-functions-arguments-return-values/exercises.py
"""

# Exercise 1: Write a function `km_to_miles(km)` that returns the distance in
#   miles (1 km = 0.621371 miles), rounded to 2 decimals. Then print the result
#   for 5 and 42.195.
#   Expected:
#   3.11
#   26.22
# TODO

# Exercise 2: Write a function `percent_change(old, new)` that returns the
#   percentage change from old to new, rounded to 1 decimal.
#   If old is 0, return None instead (you can't divide by zero).
#   Print the results for (200, 250), (80, 60) and (0, 10).
#   Expected:
#   25.0
#   -25.0
#   None
# TODO

# Exercise 3: Write a function `describe(values, decimals=2)` that returns
#   three values: the mean, the minimum and the maximum, with the mean rounded
#   to `decimals` places. Unpack the result and print it as shown.
#   Call it once with the default and once with decimals=0 (keyword argument).
#   Expected:
#   mean=71.43, min=55, max=90
#   mean=71.0, min=55, max=90
exam_scores = [72, 90, 55, 68, 81, 64, 70]
# TODO

# Exercise 4: Write a function `count_above(values, threshold)` that returns how
#   many values are strictly greater than threshold, skipping None values.
#   Give it a docstring. Use it to count readings above 30.0 and above 20.0.
#   Expected:
#   above 30.0: 2
#   above 20.0: 5
readings = [18.5, 31.2, None, 24.0, 29.9, None, 35.4, 22.1]
# TODO

# Exercise 5 (challenge): Write a small cleaning pipeline from functions.
#   a) `clean_name(raw)` returns the name stripped of spaces and in Title Case.
#   b) `parse_amount(raw)` turns text like "$1,250.50" into the float 1250.5
#      (remove "$" and "," first). Return None if the text is empty.
#   c) `clean_records(records, name_fn, amount_fn)` takes a list of
#      (name, amount) tuples plus two functions, applies them, skips any record
#      whose amount is None, and returns a list of cleaned tuples.
#   Print the cleaned list and the total amount.
#   Expected:
#   [('Ana Silva', 1250.5), ('Bo Chen', 89.99), ('Cy Okafor', 2000.0)]
#   total: 3340.49
raw_records = [
    ("  ana silva ", "$1,250.50"),
    ("BO CHEN", "$89.99"),
    ("dee  ", ""),
    ("cy okafor", "$2,000"),
]
# TODO
