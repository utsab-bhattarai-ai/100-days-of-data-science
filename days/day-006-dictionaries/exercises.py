"""Day 6 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-006-dictionaries/exercises.py
"""

# Exercise 1: Build a dictionary called `book` with the keys "title",
#   "author" and "year" (use any book you like). Print it, then print
#   how many keys it has and just the author.
#   Example: {'title': 'Factfulness', 'author': 'Hans Rosling', 'year': 2018} 3 Hans Rosling
# TODO

# Exercise 2: A product record arrived from an API.
#   1. Change the price to 899.
#   2. Add a key "in_stock" with the value True.
#   3. Remove "discount" (and print the value you removed).
#   4. Print the rating, using 0.0 if the key is missing (it is!).
#   Expected:
#   0.1
#   {'sku': 'TS-01', 'price': 899, 'in_stock': True}
#   0.0
product = {"sku": "TS-01", "price": 999, "discount": 0.1}
# TODO

# Exercise 3: Monthly sales in thousands of rupees.
#   Print the month names as a list, the total sales, the best month and
#   the average rounded to 1 decimal.
#   Expected: ['jan', 'feb', 'mar', 'apr'] 186 mar 46.5
sales = {"jan": 42, "feb": 35, "mar": 61, "apr": 48}
# TODO

# Exercise 4: Count the votes for each language using the
#   `counts.get(key, 0) + 1` pattern (no loops yet: one line per vote is fine).
#   Then print the counts and the winner.
#   Expected: {'python': 3, 'r': 1, 'sql': 2} python
votes = ["python", "r", "sql", "python", "sql", "python"]
counts = {}
# TODO

# Exercise 5 (challenge): Column data for a small table.
#   1. Add a new row: name "Dipa", age 29, city "Butwal" (append to each column).
#   2. Print the number of rows.
#   3. Print the average age rounded to 1 decimal.
#   4. Build a dict `person` for the SECOND row, with keys "name",
#      "age" and "city", and print it.
#   5. Print how many distinct cities there are (hint: Day 5).
#   Expected:
#   4
#   31.5
#   {'name': 'Bikash', 'age': 35, 'city': 'Pokhara'}
#   3
table = {
    "name": ["Asha", "Bikash", "Chen"],
    "age": [24, 35, 38],
    "city": ["Kathmandu", "Pokhara", "Kathmandu"],
}
# TODO
