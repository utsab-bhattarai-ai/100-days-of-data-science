"""Day 10 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-010-comprehensions/exercises.py
"""

# Exercise 1: Use a list comprehension to convert these distances from
#   kilometres to metres (multiply by 1000) and print the new list.
#   Expected:
#   [1500.0, 300.0, 4200.0, 50.0]
distances_km = [1.5, 0.3, 4.2, 0.05]
# TODO

# Exercise 2: Use ONE list comprehension that drops the None values AND keeps
#   only ages between 18 and 65 (inclusive). Print the result.
#   Then use a second comprehension to label each kept age "young" if it is
#   under 30, otherwise "adult".
#   Expected:
#   [23, 45, 31, 19, 64]
#   ['young', 'adult', 'adult', 'young', 'adult']
ages = [23, None, 45, 12, 31, None, 70, 19, 64]
# TODO

# Exercise 3: Build a dictionary that maps each student to their average score,
#   rounded to 1 decimal, using a dict comprehension. Then build a second dict
#   containing only the students whose average is at least 75.
#   Expected:
#   {'Ana': 81.7, 'Bo': 64.0, 'Cy': 90.0}
#   {'Ana': 81.7, 'Cy': 90.0}
scores = {"Ana": [78, 85, 82], "Bo": [60, 70, 62], "Cy": [88, 92, 90]}
# TODO

# Exercise 4: The `cities` list has inconsistent spelling. Use a set
#   comprehension to get the unique city names, stripped and in Title Case,
#   and print them sorted. Then print how many unique cities there are.
#   Expected:
#   ['Kathmandu', 'Osaka', 'Pokhara']
#   3
cities = [" kathmandu", "Pokhara", "KATHMANDU ", "osaka", "pokhara", "Osaka"]
# TODO

# Exercise 5 (challenge): `orders` is a list of orders; each order is a list of
#   (product, price, quantity) tuples.
#   a) Use a nested comprehension to flatten all line items into one list.
#   b) Build a dict {product: total revenue} for the whole list (hint: use a
#      set comprehension for the product names, then a dict comprehension with
#      sum() and a generator expression inside). Round each total to 2 decimals.
#   c) Print the products sorted by revenue, highest first, and the grand total
#      using sum() with a generator expression.
#   Expected:
#   line items: 5
#   [('book', 36.0), ('mug', 18.75), ('pen', 7.5)]
#   grand total: 62.25
orders = [
    [("pen", 1.5, 2), ("book", 12.0, 1)],
    [("mug", 6.25, 3)],
    [("book", 12.0, 2), ("pen", 1.5, 3)],
]
# TODO
