"""Day 11 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-011-error-handling/exercises.py
"""

# Exercise 1: Write a function `to_int(text)` that returns int(text), or None
#   if the text is not a whole number (catch ValueError). Then use a list
#   comprehension to convert every item of `raw_ages` and print the result.
#   Expected:
#   [34, None, 27, None, 51]
raw_ages = ["34", "unknown", "27", "", "51"]
# TODO

# Exercise 2: Write a function `average_score(scores, name)` that returns the
#   average of scores[name] rounded to 1 decimal. Handle two problems with two
#   separate `except` blocks:
#     - the name isn't in the dictionary  -> return "unknown student"
#     - the student has an empty list     -> return "no scores yet"
#   Print the result for "Ana", "Bo" and "Zed".
#   Expected:
#   Ana: 81.7
#   Bo: no scores yet
#   Zed: unknown student
scores = {"Ana": [78, 85, 82], "Bo": []}
# TODO

# Exercise 3: Write a function `check_percentage(value)` that returns the value
#   if it is between 0 and 100 (inclusive), and otherwise raises a ValueError
#   with the message "<value> is not between 0 and 100".
#   Loop over `percentages`, call the function inside a try, print "ok: <value>"
#   from an `else` block, and print "error: <message>" when it fails.
#   Expected:
#   ok: 45
#   error: 120 is not between 0 and 100
#   ok: 100
#   error: -5 is not between 0 and 100
percentages = [45, 120, 100, -5]
# TODO

# Exercise 4: This text log has one "city,temperature" reading per item. Split
#   each line on "," and convert the temperature to a float. Collect good
#   readings as (city, temp) tuples in `clean` and bad lines in `rejected`.
#   Hint: `city, temp = line.split(",")` raises ValueError when there are too
#   few or too many parts, and so does float("n/a").
#   Expected:
#   clean: [('Kathmandu', 18.5), ('Osaka', 24.0), ('Pokhara', 21.3)]
#   rejected: ['Delhi,n/a', 'Tokyo']
log = ["Kathmandu,18.5", "Delhi,n/a", "Osaka,24.0", "Tokyo", "Pokhara,21.3"]
# TODO

# Exercise 5 (challenge): Clean a list of order records.
#   a) Write `order_total(order)` that returns price * qty as a float, where
#      price is converted with float() and qty with int(). If qty is less than
#      1, raise ValueError("quantity must be at least 1").
#   b) Loop over `orders`. Add good totals to a running revenue. For bad orders,
#      count how often each exception type occurs in a dict; the type's name is
#      type(err).__name__. Catch only KeyError, TypeError and ValueError.
#   c) Print the revenue, the error counts and the share of orders rejected.
#   Expected:
#   revenue: 27.0
#   errors: {'ValueError': 2, 'KeyError': 1, 'TypeError': 1}
#   rejected: 4 of 6 (67%)
orders = [
    {"id": 1, "price": "1.50", "qty": "2"},
    {"id": 2, "price": "free", "qty": "1"},
    {"id": 3, "qty": "4"},
    {"id": 4, "price": "12.00", "qty": "2"},
    {"id": 5, "price": None, "qty": "1"},
    {"id": 6, "price": "6.25", "qty": "0"},
]
# TODO
