"""Day 8 — Loops (for, while, range, break, continue).

Run:  python days/day-008-loops/lesson.py
"""

# --- 1. for loops over a collection -------------------------------------------
prices = [12.5, 8.0, 15.25]
print("Prices with 13% tax:")
for price in prices:                      # `price` takes each value in turn
    print(f"  {price:>6} -> {price * 1.13:.2f}")

print("\nLooping over a string gives one character at a time:")
for ch in "CSV":
    print(" ", ch)

stock = {"apples": 40, "pears": 0, "plums": 12}
print("\nLooping over a dictionary with .items():")
for fruit, qty in stock.items():          # unpack each (key, value) pair
    status = "OUT OF STOCK" if qty == 0 else f"{qty} left"
    print(f"  {fruit}: {status}")

# --- 2. range(): counting loops -----------------------------------------------
print()
print("range(5)        ->", list(range(5)))          # stop is NOT included
print("range(1, 6)     ->", list(range(1, 6)))
print("range(0, 20, 5) ->", list(range(0, 20, 5)))   # start, stop, step
print("range(5, 0, -1) ->", list(range(5, 0, -1)))   # counting down
for day in range(1, 4):
    print("Day", day)

# --- 3. The accumulator pattern: totals, counts, max ---------------------------
print()
total, count = 0, 0
for price in prices:
    total += price                        # running total
    count += 1                            # running count
mean = total / count
print(f"total={total}, count={count}, mean={mean:.2f}")

# Track the largest value seen so far.
largest = prices[0]
for price in prices:
    if price > largest:
        largest = price
print(f"largest price: {largest} (same as max(prices): {max(prices)})")

# Frequency table: how often does each colour appear?
colours = ["red", "blue", "red", "green", "red", "blue"]
counts = {}
for colour in colours:
    counts[colour] = counts.get(colour, 0) + 1
print("colour counts:", counts)

# Building a new list from an old one (filtering).
expensive = []
for price in prices:
    if price > 10:
        expensive.append(price)
print("prices over 10:", expensive)

# --- 4. enumerate() and zip() ---------------------------------------------------
print()
for i, name in enumerate(["Ana", "Bo", "Chen"], start=1):
    print(f"{i}. {name}")                 # position + value

names = ["Ana", "Bo", "Chen"]
scores = [88, 92, 79]
for name, score in zip(names, scores):    # walk two lists side by side
    print(f"{name}: {score}")
# zip stops at the shortest list, so mismatched lengths won't crash (but may hide bugs).

# --- 5. break and continue ------------------------------------------------------
print()
readings = [21.5, None, 22.1, -999, 23.0]
for r in readings:
    if r is None:
        print("  missing value, skipping")
        continue                          # skip to the next item
    if r == -999:                         # sentinel value: "sensor failed"
        print("  sensor failure, stopping")
        break                             # leave the loop completely
    print("  reading:", r)
# 23.0 is never printed because the loop stopped at -999.

# break is handy for "find the first match".
orders = [("A1", 30), ("A2", 250), ("A3", 410)]
for order_id, amount in orders:
    if amount > 200:
        print("First large order:", order_id, amount)
        break

# --- 6. while loops ---------------------------------------------------------------
print()
balance, years = 1000, 0
while balance < 2000:                     # repeat while the condition is True
    balance *= 1.07                       # 7% growth per year
    years += 1
print(f"Money doubles after {years} years (balance {balance:.2f})")

# A while loop that counts down; something inside must make the condition False.
countdown = 3
while countdown > 0:
    print("countdown:", countdown)
    countdown -= 1
print("Liftoff!")
