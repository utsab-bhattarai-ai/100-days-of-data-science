"""Day 6 — Solutions.

Run:  python days/day-006-dictionaries/solutions.py
"""

# Exercise 1
book = {"title": "Factfulness", "author": "Hans Rosling", "year": 2018}
print(book, len(book), book["author"])

# Exercise 2
product = {"sku": "TS-01", "price": 999, "discount": 0.1}
product["price"] = 899
product["in_stock"] = True
removed = product.pop("discount")
print(removed)                         # 0.1
print(product)                         # {'sku': 'TS-01', 'price': 899, 'in_stock': True}
print(product.get("rating", 0.0))      # 0.0

# Exercise 3
sales = {"jan": 42, "feb": 35, "mar": 61, "apr": 48}
total = sum(sales.values())
best = max(sales, key=sales.get)
average = round(total / len(sales), 1)
print(list(sales.keys()), total, best, average)   # ['jan', 'feb', 'mar', 'apr'] 186 mar 46.5

# Exercise 4
votes = ["python", "r", "sql", "python", "sql", "python"]
counts = {}
counts[votes[0]] = counts.get(votes[0], 0) + 1
counts[votes[1]] = counts.get(votes[1], 0) + 1
counts[votes[2]] = counts.get(votes[2], 0) + 1
counts[votes[3]] = counts.get(votes[3], 0) + 1
counts[votes[4]] = counts.get(votes[4], 0) + 1
counts[votes[5]] = counts.get(votes[5], 0) + 1
print(counts, max(counts, key=counts.get))   # {'python': 3, 'r': 1, 'sql': 2} python

# Exercise 5 (challenge)
table = {
    "name": ["Asha", "Bikash", "Chen"],
    "age": [24, 35, 38],
    "city": ["Kathmandu", "Pokhara", "Kathmandu"],
}
table["name"].append("Dipa")
table["age"].append(29)
table["city"].append("Butwal")

n_rows = len(table["name"])
print(n_rows)                                          # 4
print(round(sum(table["age"]) / n_rows, 1))            # 31.5

person = {
    "name": table["name"][1],
    "age": table["age"][1],
    "city": table["city"][1],
}
print(person)                                          # {'name': 'Bikash', 'age': 35, 'city': 'Pokhara'}
print(len(set(table["city"])))                         # 3
