"""Day 10 — Comprehensions (list, dict, set).

Run:  python days/day-010-comprehensions/lesson.py
"""

# --- 1. From loop to list comprehension ----------------------------------------
temps_f = [68, 75, 59, 82]

# The Day 8 way: empty list, loop, append
temps_c_loop = []
for f in temps_f:
    temps_c_loop.append(round((f - 32) * 5 / 9, 1))

# The comprehension way: [expression for item in iterable]
temps_c = [round((f - 32) * 5 / 9, 1) for f in temps_f]

print("loop version         :", temps_c_loop)
print("comprehension version:", temps_c)
print("same result?         :", temps_c == temps_c_loop)
print("original unchanged   :", temps_f)


# --- 2. Filtering with if (at the end) ------------------------------------------
readings = [18.5, None, 24.0, None, 31.2]
valid = [r for r in readings if r is not None]   # drop missing values
hot = [r for r in valid if r > 20]               # keep only warm readings

print()
print("valid readings:", valid)
print("hot readings  :", hot)


# --- 3. Choosing a value with if ... else (at the front) ------------------------
scores = [72, 45, 88, 59]
labels = ["pass" if s >= 60 else "fail" for s in scores]   # every item kept
print()
print("scores:", scores)
print("labels:", labels)

# Common cleaning trick: replace missing values instead of dropping them
filled = [r if r is not None else 0.0 for r in readings]
print("missing filled with 0.0:", filled)


# --- 4. Calling functions inside a comprehension --------------------------------
names = ["  ana ", "BO", "cy  "]
clean = [n.strip().title() for n in names]       # string methods (Day 3)
print()
print("clean names:", clean)


def to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius (from Day 9)."""
    return (fahrenheit - 32) * 5 / 9


print("via function:", [round(to_celsius(f), 1) for f in temps_f])

# Build (name, length) tuples in one go
print("name lengths:", [(n, len(n)) for n in clean])


# --- 5. Dict comprehensions -----------------------------------------------------
products = ["pen", "book", "mug"]
prices = [1.5, 12.0, 6.25]

price_of = {p: c for p, c in zip(products, prices)}             # build a lookup
with_tax = {p: round(c * 1.13, 2) for p, c in price_of.items()} # transform values
cheap = {p: c for p, c in price_of.items() if c < 10}           # filter entries

print()
print("price_of:", price_of)
print("with_tax:", with_tax)
print("cheap   :", cheap)

# Invert a mapping: code -> name becomes name -> code
codes = {"NP": "Nepal", "JP": "Japan", "IN": "India"}
print("inverted:", {name: code for code, name in codes.items()})


# --- 6. Set comprehensions ------------------------------------------------------
emails = ["ana@gmail.com", "bo@yahoo.com", "cy@gmail.com"]
domains = {e.split("@")[1] for e in emails}      # unique values only
print()
print("domains:", sorted(domains))               # sorted() for a stable printout


# --- 7. Nested loops and flattening ---------------------------------------------
weekly = [[3, 5], [2, 8, 1], [4]]
all_sales = [x for week in weekly for x in week]  # outer loop first, then inner
print()
print("weekly   :", weekly)
print("flattened:", all_sales)

# The same thing as nested loops, for comparison
flat_loop = []
for week in weekly:
    for x in week:
        flat_loop.append(x)
print("loop version matches:", flat_loop == all_sales)


# --- 8. Generator expressions inside sum, max, any ------------------------------
basket = [(2.0, 3), (5.0, 1)]                    # (price, quantity)
total = sum(p * q for p, q in basket)            # no list is built
print()
print("basket total        :", total)
print("any reading above 30:", any(r > 30 for r in valid))
print("all readings above 0:", all(r > 0 for r in valid))
print("longest name length :", max(len(n) for n in clean))
