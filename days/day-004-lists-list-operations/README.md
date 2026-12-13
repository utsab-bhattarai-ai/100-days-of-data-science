# Day 4 — Lists & List Operations

**Phase 1: Python Fundamentals** · Level: absolute beginner

## Why this matters for data science
A dataset is a collection of values: daily temperatures, test scores, product prices.
The list is Python's basic container for an ordered collection, and later tools such as NumPy arrays and pandas columns build on the same ideas.
Yesterday `split()` gave you a list of pieces; today you learn what to do with it.

## 1. Creating lists and measuring them
```python
temps = [21.5, 23.0, 19.8, 25.1, 22.4]   # square brackets, comma-separated
mixed = ["Kathmandu", 1400, True]        # items can have different types
empty = []
len(temps)                               # 5
list("abc")                              # ['a', 'b', 'c']
"a,b,c".split(",")                       # ['a', 'b', 'c']
```

## 2. Indexing and slicing (same rules as strings)
```python
temps[0]        # 21.5   first
temps[-1]       # 22.4   last
temps[1:3]      # [23.0, 19.8]   end excluded
temps[:3]       # first three
temps[::2]      # every second value
```
Unlike strings, lists are **mutable**: you can change them in place.
```python
temps[2] = 20.1          # fix a bad reading
```

## 3. Adding and removing items
```python
scores = [72, 85]
scores.append(90)            # [72, 85, 90]       add one to the end
scores.extend([60, 77])      # [72, 85, 90, 60, 77]  add many
scores.insert(0, 100)        # put 100 at position 0
scores.remove(60)            # delete the first 60 (by value)
last = scores.pop()          # remove and return the last item
del scores[0]                # delete by position
```
Watch out: `append()`, `sort()` and similar methods change the list and **return `None`**. Don't write `scores = scores.append(5)`.

## 4. Searching and summarising
These built-ins replace a lot of manual counting:
```python
prices = [120, 85, 300, 85, 45]
85 in prices           # True
prices.index(300)      # 2     (position of first match)
prices.count(85)       # 2
sum(prices)            # 635
min(prices), max(prices)   # (45, 300)
sum(prices) / len(prices)  # 127.0  — the mean
```

## 5. Sorting
```python
sorted(prices)                 # new sorted list, original unchanged
sorted(prices, reverse=True)   # largest first
prices.sort()                  # sorts in place, returns None
names = ["sita", "Ram", "anil"]
sorted(names, key=str.lower)   # ['anil', 'Ram', 'sita'] — ignore case
```
Sorting then slicing gives quick answers: `sorted(prices)[-3:]` is the top three.
The median is the middle value of the sorted list.

## 6. Copying, combining and nesting
```python
a = [1, 2, 3]
b = a            # NOT a copy, both names point to the same list
c = a.copy()     # a real copy (also a[:] or list(a))
a + [4, 5]       # [1, 2, 3, 4, 5]  — new list
[0] * 3          # [0, 0, 0]
table = [["Kathmandu", 1400], ["Pokhara", 822]]   # a list of rows
table[1][0]      # 'Pokhara'
```
A list of lists is what a small table looks like before you meet pandas.

## Key takeaways
- Lists are ordered, mutable and can hold any type.
- Indexing and slicing work exactly like strings.
- `append`, `extend`, `insert`, `remove`, `pop` change the list in place.
- `sum`, `min`, `max`, `len`, `sorted` give quick statistics.
- `b = a` shares one list; use `.copy()` when you need an independent one.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
