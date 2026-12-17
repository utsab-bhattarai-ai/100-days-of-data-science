# Day 7 — Conditionals (`if` / `elif` / `else`)

**Phase 1: Python Fundamentals** · Level: absolute beginner

## Why this matters for data science
Data work is full of decisions. Is this value missing? Is this reading an outlier? Which bucket ("low", "medium" or "high") does this customer belong in?
**Conditionals** let your code take a different path depending on the data. You'll use them to validate records, flag bad values, put numbers into categories and handle edge cases such as an empty list before you divide by its length.
Later, pandas lets you do the same thing to a whole column at once with `np.where` and `pd.cut`. Those ideas start here.

## 1. Comparisons give booleans
```python
temp = 31.5
temp > 30        # True
temp == 30       # False: == compares, = assigns
temp != 30       # True
"a" < "b"        # True: strings compare alphabetically
```
Every comparison is a `True`/`False` value (Day 1's `bool`), and that's what `if` checks.

## 2. `if` and `else`
```python
if temp > 30:
    print("Heat warning")      # runs only when the condition is True
else:
    print("Normal")            # runs otherwise
```
The colon `:` and the **indentation** (4 spaces) mark which lines belong to the block. You don't need an `else` if nothing should happen otherwise.

## 3. `elif` chains: binning values
```python
bmi = 27.3
if bmi < 18.5:
    category = "underweight"
elif bmi < 25:
    category = "normal"
elif bmi < 30:
    category = "overweight"
else:
    category = "obese"
```
Python checks from top to bottom and runs **only the first** block whose condition is `True`, so the order matters. Because `bmi < 18.5` was already ruled out, `elif bmi < 25` really means "18.5 ≤ bmi < 25".

## 4. Combining conditions: `and`, `or`, `not`
```python
age, income = 34, 52_000
age >= 18 and income > 30_000      # both must be True
age < 18 or age > 65               # at least one must be True
not (age < 18)                     # flips True/False
18 <= age < 65                     # chained comparison, same as 18 <= age and age < 65
city in {"Kathmandu", "Lalitpur"}  # membership test (Day 5) inside a condition
```
`and` and `or` **short-circuit**: `x is not None and x > 0` never checks `x > 0` when `x` is `None`, so it can't crash.

## 5. Truthiness and `None`
```python
values = []
if not values:                 # empty list/str/dict/set, 0 and None count as False
    print("No data!")

reading = None
if reading is None:            # use `is None`, not == None
    print("Missing value")
```
The usual guard before an average is `if values:` followed by `sum(values) / len(values)`, which avoids a division by zero.
Watch out: a reading of `0` is also "falsy", so use `is None` when you mean "missing".

## 6. One-line conditional expressions
```python
score = 72
label = "pass" if score >= 50 else "fail"    # value_if_true if condition else value_if_false
```
It's handy for short either/or labels. Use a full `if`/`elif` block when there are more than two outcomes.

## Key takeaways
- Comparisons (`==`, `!=`, `<`, `>=` …) produce `True`/`False`, and `if` runs a block only when its condition is `True`.
- In an `elif` chain only the **first** matching branch runs, so put the conditions in a sensible order.
- `and`, `or` and `not` combine conditions, and `low <= x < high` checks a range.
- Empty containers, `0` and `None` are falsy. Test for a missing value with `is None`.
- `a if cond else b` picks one of two values in a single line.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
