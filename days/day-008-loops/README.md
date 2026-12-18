# Day 8 — Loops (`for`, `while`, `range`, `break`, `continue`)

**Phase 1: Python Fundamentals** · Level: absolute beginner

## Why this matters for data science
A dataset is a collection of many records, and you rarely want to handle them one line of code at a time.
**Loops** repeat a block of code once for every item: every row in a file, every reading from a sensor, every customer in a list. With a loop and yesterday's conditionals you can total a column, count categories, find the largest value or skip bad records.
Later, pandas and NumPy will run these loops for you (much faster) on whole columns. Knowing what a loop does makes those tools much easier to understand.

## 1. `for` loops over a collection
```python
prices = [12.5, 8.0, 15.25]
for price in prices:
    print(price * 1.13)        # runs once per item, `price` takes each value in turn
```
A `for` loop works on anything you can step through: lists, tuples, sets, strings (one character at a time) and dictionaries.
```python
stock = {"apples": 40, "pears": 0}
for fruit, qty in stock.items():    # unpack each (key, value) pair
    print(fruit, qty)
```

## 2. `range()`: counting loops
```python
range(5)          # 0, 1, 2, 3, 4      (stop is NOT included)
range(1, 6)       # 1, 2, 3, 4, 5
range(0, 20, 5)   # 0, 5, 10, 15       (start, stop, step)
for day in range(1, 8):
    print("Day", day)
```

## 3. The accumulator pattern: totals, counts, max
```python
total, count = 0, 0
for price in prices:
    total += price             # running total
    count += 1
mean = total / count

counts = {}                    # frequency table (Day 6's .get())
for colour in ["red", "blue", "red"]:
    counts[colour] = counts.get(colour, 0) + 1   # {'red': 2, 'blue': 1}
```
Start with an "empty" value before the loop and update it inside. This one pattern is behind `sum`, `len`, `max` and pandas' `value_counts()`.

## 4. `enumerate()` and `zip()`
```python
for i, name in enumerate(["Ana", "Bo"], start=1):
    print(i, name)                     # 1 Ana / 2 Bo: position + value

names  = ["Ana", "Bo"]
scores = [88, 92]
for name, score in zip(names, scores):  # walk two lists side by side
    print(f"{name}: {score}")
```
Prefer these over `for i in range(len(names))`. They're clearer and harder to get wrong.

## 5. `break` and `continue`
```python
readings = [21.5, None, 22.1, -999, 23.0]
for r in readings:
    if r is None:
        continue               # skip this item, go to the next one
    if r == -999:              # sentinel value meaning "sensor failed"
        print("Sensor failure, stopping")
        break                  # leave the loop completely
    print(r)
```
`continue` skips bad records. `break` stops early, for example once you've found what you were looking for.

## 6. `while` loops
```python
balance, years = 1000, 0
while balance < 2000:          # repeat as long as the condition is True
    balance *= 1.07            # 7% growth per year
    years += 1
print(years)                   # 11
```
Use `while` when you don't know in advance how many steps you need. Make sure something inside the loop eventually makes the condition `False`, or it will run forever (press `Ctrl+C` to stop it).

## Key takeaways
- `for item in collection:` runs the block once per item, and `range(start, stop, step)` gives you numbers to count with.
- The accumulator pattern (start empty, update inside the loop) computes totals, counts, maxima and frequency tables.
- `enumerate()` gives positions and `zip()` pairs up lists, so you seldom need `range(len(...))`.
- `continue` skips to the next item and `break` exits the loop.
- `while condition:` repeats until the condition is `False`, so make sure it eventually is.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
