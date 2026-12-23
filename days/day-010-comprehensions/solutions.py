"""Day 10 — Solutions.

Run:  python days/day-010-comprehensions/solutions.py
"""

# Exercise 1
distances_km = [1.5, 0.3, 4.2, 0.05]
distances_m = [round(d * 1000, 1) for d in distances_km]   # round hides float noise
print(distances_m)                     # [1500.0, 300.0, 4200.0, 50.0]


# Exercise 2
ages = [23, None, 45, 12, 31, None, 70, 19, 64]
# `is not None` is checked first, so the comparison never sees a None
working_age = [a for a in ages if a is not None and 18 <= a <= 65]
print(working_age)                     # [23, 45, 31, 19, 64]

groups = ["young" if a < 30 else "adult" for a in working_age]
print(groups)                          # ['young', 'adult', 'adult', 'young', 'adult']


# Exercise 3
scores = {"Ana": [78, 85, 82], "Bo": [60, 70, 62], "Cy": [88, 92, 90]}
averages = {name: round(sum(s) / len(s), 1) for name, s in scores.items()}
print(averages)                        # {'Ana': 81.7, 'Bo': 64.0, 'Cy': 90.0}

top = {name: avg for name, avg in averages.items() if avg >= 75}
print(top)                             # {'Ana': 81.7, 'Cy': 90.0}


# Exercise 4
cities = [" kathmandu", "Pokhara", "KATHMANDU ", "osaka", "pokhara", "Osaka"]
unique_cities = {c.strip().title() for c in cities}   # the set removes duplicates
print(sorted(unique_cities))           # ['Kathmandu', 'Osaka', 'Pokhara']
print(len(unique_cities))              # 3


# Exercise 5 (challenge)
orders = [
    [("pen", 1.5, 2), ("book", 12.0, 1)],
    [("mug", 6.25, 3)],
    [("book", 12.0, 2), ("pen", 1.5, 3)],
]

# a) flatten: outer loop over orders, inner loop over items in each order
items = [item for order in orders for item in order]
print("line items:", len(items))       # 5

# b) revenue per product
products = {name for name, _, _ in items}
revenue = {
    p: round(sum(price * qty for name, price, qty in items if name == p), 2)
    for p in products
}

# c) sort by revenue (the second element of each pair), highest first
def by_revenue(pair):
    return pair[1]


ranked = sorted(revenue.items(), key=by_revenue, reverse=True)
print(ranked)                          # [('book', 36.0), ('mug', 18.75), ('pen', 7.5)]

grand_total = sum(price * qty for _, price, qty in items)
print("grand total:", round(grand_total, 2))   # 62.25
