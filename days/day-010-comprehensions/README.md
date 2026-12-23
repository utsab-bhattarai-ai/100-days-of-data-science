# Day 10 — Comprehensions (list, dict, set)

**Phase 1: Python Fundamentals** · Level: beginner

## Why this matters for data science
On Day 8 you built new lists with a loop: start with `[]`, loop, `append`. On Day 9 you wrapped that in functions like `apply_to_all`.
That "loop + append" pattern is so common that Python has a one-line shortcut for it: the **comprehension**. Converting units, cleaning text, filtering out missing values, building a lookup table: each of these becomes a single readable line.
Comprehensions are everywhere in real data code, and the habit of thinking "transform every item, keep some of them" is exactly how you'll later think about pandas columns.

## 1. From loop to list comprehension
```python
temps_f = [68, 75, 59, 82]

# The Day 8 way
temps_c = []
for f in temps_f:
    temps_c.append(round((f - 32) * 5 / 9, 1))

# The comprehension way: [expression for item in iterable]
temps_c = [round((f - 32) * 5 / 9, 1) for f in temps_f]   # [20.0, 23.9, 15.0, 27.8]
```
Read it left to right: "give me *this expression* **for** each `f` **in** `temps_f`". The result is always a new list; the original is unchanged.

## 2. Filtering with `if`
```python
readings = [18.5, None, 24.0, None, 31.2]
valid = [r for r in readings if r is not None]   # [18.5, 24.0, 31.2]
hot   = [r for r in valid if r > 20]             # [24.0, 31.2]
```
An `if` at the **end** decides which items are *kept*. Items that fail the test are simply dropped.

## 3. Choosing a value with `if ... else`
```python
scores = [72, 45, 88, 59]
labels = ["pass" if s >= 60 else "fail" for s in scores]   # ['pass', 'fail', 'pass', 'fail']
```
An `if ... else` at the **front** keeps every item but picks *which value* to produce. Remember: filter at the end, choose at the front.

## 4. Calling functions inside a comprehension
```python
names = ["  ana ", "BO", "cy  "]
clean = [n.strip().title() for n in names]        # ['Ana', 'Bo', 'Cy']

def to_celsius(f):
    return (f - 32) * 5 / 9

[round(to_celsius(f), 1) for f in temps_f]        # reuse Day 9 functions
```
Any expression works: string methods, your own functions, arithmetic, tuples.

## 5. Dict comprehensions
```python
products = ["pen", "book", "mug"]
prices   = [1.5, 12.0, 6.25]

price_of = {p: c for p, c in zip(products, prices)}          # {'pen': 1.5, 'book': 12.0, 'mug': 6.25}
with_tax = {p: round(c * 1.13, 2) for p, c in price_of.items()}
cheap    = {p: c for p, c in price_of.items() if c < 10}     # {'pen': 1.5, 'mug': 6.25}
```
Use `{key: value for ...}` to build lookup tables or to transform every value in a dictionary.

## 6. Set comprehensions
```python
emails = ["ana@gmail.com", "bo@yahoo.com", "cy@gmail.com"]
domains = {e.split("@")[1] for e in emails}      # {'gmail.com', 'yahoo.com'}
```
Same braces as a dict, but with no `key:` part. A set keeps only the **unique** results, which makes it handy for "which categories appear?".

## 7. Nested loops and flattening
```python
weekly = [[3, 5], [2, 8, 1], [4]]
all_sales = [x for week in weekly for x in week]  # [3, 5, 2, 8, 1, 4]
```
The `for` clauses appear in the same order as nested loops would. Keep it to two levels: if a comprehension gets hard to read, a normal loop is the better choice.

## 8. Comprehensions vs. `sum`, `max` and friends
```python
total = sum(p * q for p, q in [(2.0, 3), (5.0, 1)])   # 11.0, no brackets needed
any(r > 30 for r in valid)                             # True: is any reading above 30?
```
Without the square brackets this is a *generator expression*: it feeds values one at a time straight into `sum`, `max`, `any` or `all` without building a list first.

## Key takeaways
- `[expr for x in items]` builds a new list: the one-line version of loop + `append`.
- `if` at the end **filters** items; `a if cond else b` at the front **chooses** a value.
- `{k: v for ...}` builds dictionaries; `{x for ...}` builds sets of unique values.
- Two `for` clauses flatten a list of lists; beyond that, use a regular loop.
- Drop the brackets inside `sum()`, `max()`, `any()` to use a generator expression.
- Prefer readability: a comprehension should fit on one line and be read in one go.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
