# Day 5 — Tuples & Sets

**Phase 1: Python Fundamentals** · Level: absolute beginner

## Why this matters for data science
Yesterday's list is the general-purpose container, and two more containers cover jobs a list does poorly.
A **tuple** is a fixed record that shouldn't change, such as a GPS point `(27.7, 85.3)` or a row `("Kathmandu", 1400)`. Functions that return several values hand them back as a tuple, and later `df.shape` in pandas is one too.
A **set** holds only unique values and answers membership questions fast. You use it to find distinct categories, remove duplicates and compare two groups of IDs.

## 1. Creating tuples
```python
point = (27.7172, 85.3240)        # parentheses, comma-separated
row = ("Kathmandu", 1400, True)   # mixed types are fine
single = (42,)                    # one item needs a trailing comma!
not_a_tuple = (42)                # this is just the int 42
tuple([1, 2, 3])                  # (1, 2, 3) — from a list
len(row)                          # 3
```

## 2. Tuples are read-only
Indexing and slicing work like lists, but you cannot change a tuple:
```python
row[0]          # 'Kathmandu'
row[-1]         # True
row[:2]         # ('Kathmandu', 1400)
row[0] = "X"    # TypeError: 'tuple' object does not support item assignment
row.count(1400), row.index(True)   # the only two methods
```
To "change" a tuple, build a new one: `row = ("Lalitpur",) + row[1:]`.
Being read-only is useful because a record can't be changed by accident.

## 3. Unpacking
Assign each item of a tuple to its own name in one line:
```python
lat, lon = point                  # lat = 27.7172, lon = 85.3240
city, elevation, capital = row
a, b = 1, 2
a, b = b, a                       # swap without a temp variable
first, *rest = [10, 20, 30, 40]   # first = 10, rest = [20, 30, 40]
low, high = min(prices), max(prices)
```
`divmod(17, 5)` returns the tuple `(3, 2)`, so `q, r = divmod(17, 5)` unpacks it.

## 4. Creating sets
```python
colors = {"red", "blue", "red", "green"}   # {'red', 'blue', 'green'} — duplicates vanish
set([3, 1, 3, 2, 1])                       # {1, 2, 3}
empty = set()                              # NOT {} — that's an empty dict
len(colors)                                # 3
```
Sets are **unordered**: there is no `colors[0]`, and the print order can vary.
Use `sorted(colors)` when you need a stable order.

## 5. Changing sets and checking membership
```python
tags = {"python", "data"}
tags.add("stats")         # add one item (adding a duplicate does nothing)
tags.update(["ml", "ai"]) # add many
tags.discard("ai")        # remove if present, no error if missing
tags.remove("ml")         # remove, KeyError if missing
"data" in tags            # True — fast even for huge sets
```
Counting distinct values is one line: `len(set(survey_answers))`.

## 6. Set operations: comparing groups
```python
jan = {"ana", "bikash", "chen", "dipa"}    # customers who bought in January
feb = {"chen", "dipa", "emil"}             # customers who bought in February

jan | feb      # union: anyone who bought   {'ana','bikash','chen','dipa','emil'}
jan & feb      # intersection: bought both months  {'chen','dipa'}
jan - feb      # difference: bought in Jan, not Feb (churned) {'ana','bikash'}
jan ^ feb      # symmetric difference: exactly one month
{"chen"} <= jan   # subset check: True
```
These answer common analysis questions such as retained customers, new customers and IDs missing from one table.

## Key takeaways
- Tuples are ordered and **immutable**. Use them for fixed records and multiple return values.
- A one-item tuple needs a trailing comma: `(42,)`.
- Unpacking (`lat, lon = point`) is one of the most common patterns in Python.
- Sets are unordered and hold **unique** items. `set(list)` removes duplicates.
- `|`, `&`, `-` and `^` compare groups quickly. `in` on a set is fast.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
