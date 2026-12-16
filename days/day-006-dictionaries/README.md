# Day 6 — Dictionaries

**Phase 1: Python Fundamentals** · Level: absolute beginner

## Why this matters for data science
Lists find items by position and sets only hold unique values. A **dictionary** finds a value by its **key**, such as a name or an ID.
Real data is full of key→value pairs: a customer ID and the customer's details, a column name and its values, or a category and its count.
A JSON response from a web API loads into Python as dictionaries. A pandas DataFrame can be built from a dict that maps column names to lists, and `value_counts()` gives you the same kind of category→count mapping.

## 1. Creating dictionaries
```python
patient = {"id": 17, "age": 42, "smoker": False}   # {key: value, ...}
empty = {}                                         # empty dict (empty set is set())
dict(city="Pokhara", pop=518_000)                  # keyword form
dict([("a", 1), ("b", 2)])                         # from (key, value) tuples
len(patient)                                       # 3 key-value pairs
```
Keys must be **unique** and **immutable**: strings, numbers and tuples work as keys, but lists don't. Values can be anything.

## 2. Reading values
```python
patient["age"]                 # 42
patient["weight"]              # KeyError: the key doesn't exist
patient.get("weight")          # None, no error
patient.get("weight", 70.0)    # 70.0, the default you give
"smoker" in patient            # True. `in` checks KEYS, not values
```
Use `[]` when the key must exist and `.get()` when it might be missing, which often happens with messy real data.

## 3. Adding, changing and removing
```python
patient["weight"] = 68.5       # add a new key
patient["age"] = 43            # overwrite an existing key
patient.update({"bmi": 23.1, "age": 44})   # add/overwrite several at once
removed = patient.pop("smoker")            # remove and return the value
patient.setdefault("visits", 0)            # set only if missing
del patient["bmi"]                         # delete a key
```
Assigning to a key that already exists replaces the value. A dict never holds duplicate keys.

## 4. Keys, values and items
```python
prices = {"apple": 120, "banana": 60, "mango": 200}
list(prices.keys())      # ['apple', 'banana', 'mango']
list(prices.values())    # [120, 60, 200]
list(prices.items())     # [('apple', 120), ('banana', 60), ('mango', 200)]
sum(prices.values())     # 380
max(prices, key=prices.get)   # 'mango': the key with the biggest value
```
Since Python 3.7, dicts keep **insertion order**. `items()` gives `(key, value)` tuples, which you can unpack just like yesterday's tuples.
On Day 8 you'll loop over them with `for name, price in prices.items():`.

## 5. Counting with a dictionary
Counting how often each category appears is one of the most common jobs in data work:
```python
counts = {}
counts["red"] = counts.get("red", 0) + 1    # 0 + 1 → 1
counts["red"] = counts.get("red", 0) + 1    # 1 + 1 → 2
```
`.get(key, 0)` means "the current count, or 0 if this is the first one". Once you have loops (Day 8), this pattern counts a whole column.

## 6. Nested dictionaries: records and columns
```python
# A record: one row, like a JSON object
user = {"name": "Asha", "address": {"city": "Lalitpur", "zip": "44700"}}
user["address"]["city"]          # 'Lalitpur'

# Column-oriented data, which is exactly how you'll build a pandas DataFrame
data = {"city": ["Kathmandu", "Pokhara"], "temp": [18.5, 21.0]}
data["temp"][1]                  # 21.0
data["temp"].append(16.0)        # values can be lists you change in place
```
Chain the `[]` lookups to go one level deeper each time.

## Key takeaways
- A dict maps unique, immutable **keys** to **values**: `{"id": 17}`.
- `d[key]` raises `KeyError` when the key is missing. `d.get(key, default)` doesn't.
- `in` checks keys. `.keys()`, `.values()` and `.items()` give the parts of the dict.
- `d.get(k, 0) + 1` is the standard counting pattern.
- Nested dicts look like JSON, and a dict of lists looks like a table of columns.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
