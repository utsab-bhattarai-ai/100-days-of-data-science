"""Day 4 — Lists & list operations.

Run:  python days/day-004-lists-list-operations/lesson.py
"""

# --- 1. Creating lists and measuring them -----------------------------------
temps = [21.5, 23.0, 19.8, 25.1, 22.4]      # five daily temperature readings (°C)
mixed = ["Kathmandu", 1400, True]           # mixed types are allowed
empty = []
print("Temps:", temps, "| count:", len(temps))
print("Mixed:", mixed, "| empty has", len(empty), "items")
print("list('abc')      ->", list("abc"))
print("split into a list->", "a,b,c".split(","))

# --- 2. Indexing and slicing -------------------------------------------------
print("\nFirst  temps[0]   :", temps[0])
print("Last   temps[-1]  :", temps[-1])
print("Slice  temps[1:3] :", temps[1:3])
print("First3 temps[:3]  :", temps[:3])
print("Step   temps[::2] :", temps[::2])

# Lists are mutable: fix a bad reading in place.
temps[2] = 20.1
print("After fixing index 2:", temps)

# --- 3. Adding and removing items -------------------------------------------
scores = [72, 85]
scores.append(90)
print("\nappend(90)       :", scores)
scores.extend([60, 77])
print("extend([60, 77]) :", scores)
scores.insert(0, 100)
print("insert(0, 100)   :", scores)
scores.remove(60)
print("remove(60)       :", scores)
last = scores.pop()
print("pop() returned", last, "->", scores)
del scores[0]
print("del scores[0]    :", scores)

# Common mistake: methods that change a list return None.
result = scores.append(5)
print("scores.append(5) returns:", result, "| list is now:", scores)

# --- 4. Searching and summarising -------------------------------------------
prices = [120, 85, 300, 85, 45]
print("\nPrices:", prices)
print("85 in prices     :", 85 in prices)
print("index of 300     :", prices.index(300))
print("count of 85      :", prices.count(85))
print("sum / min / max  :", sum(prices), min(prices), max(prices))
mean_price = sum(prices) / len(prices)
print(f"mean price       : {mean_price:.2f}")

# --- 5. Sorting --------------------------------------------------------------
print("\nsorted(prices)            :", sorted(prices))
print("sorted(..., reverse=True) :", sorted(prices, reverse=True))
print("original unchanged        :", prices)
print("top three                 :", sorted(prices)[-3:])

ordered = sorted(prices)
median = ordered[len(ordered) // 2]          # odd length -> middle item
print("median (odd length)       :", median)

prices.sort()                                # in place
print("after prices.sort()       :", prices)

names = ["sita", "Ram", "anil"]
print("default sort (A-Z before a-z):", sorted(names))
print("case-insensitive sort        :", sorted(names, key=str.lower))

# --- 6. Copying, combining and nesting --------------------------------------
a = [1, 2, 3]
b = a              # same list, two names
c = a.copy()       # independent copy
a.append(99)
print("\na:", a, "| b (alias):", b, "| c (copy):", c)
print("a + [4, 5]:", a + [4, 5])
print("[0] * 3   :", [0] * 3)

table = [["Kathmandu", 1400], ["Pokhara", 822]]   # rows: [city, elevation_m]
print("table      :", table)
print("table[1]   :", table[1])
print("table[1][0]:", table[1][0])
print(f"{table[0][0]} is {table[0][1] - table[1][1]} m higher than {table[1][0]}")
