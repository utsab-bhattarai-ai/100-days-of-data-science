# Day 9 — Functions, arguments & return values

**Phase 1: Python Fundamentals** · Level: beginner

## Why this matters for data science
Yesterday you wrote loops that compute a mean or clean a list of readings. If you need that same calculation on ten different columns, copying the loop ten times is slow and error-prone.
A **function** packs a piece of logic under a name so you can reuse it: `mean(prices)`, `clean(temps)`, `to_celsius(f)`. Every data-cleaning script, every pandas `.apply()`, and every machine-learning pipeline is built from small functions like these.
You have already been *calling* functions (`print`, `len`, `round`). Today you learn to *write* them.

## 1. Defining and calling a function
```python
def greet(name):               # `def`, a name, parameters in (), then a colon
    print(f"Hello, {name}!")   # the indented block is the function body

greet("Ana")                   # call it: Hello, Ana!
greet("Bo")                    # reuse it: Hello, Bo!
```
Defining a function does nothing on its own. The body only runs when you call it.

## 2. `return`: sending a value back
```python
def mean(values):
    total = 0
    for v in values:
        total += v
    return total / len(values)  # hand the result back to the caller

avg = mean([10, 20, 30])        # 20.0, stored in a variable
print(round(mean([1, 2]), 1))   # results can feed straight into other calls
```
`print` only shows a value; `return` gives it back so you can keep using it. A function without `return` returns `None`.
`return` also ends the function immediately, which is handy for early exits:
```python
def safe_divide(a, b):
    if b == 0:
        return None            # stop here, skip the rest
    return a / b
```

## 3. Parameters: positional, keyword and default values
```python
def add_tax(price, rate=0.13):          # `rate` has a default value
    return round(price * (1 + rate), 2)

add_tax(100)                 # 113.0   uses the default rate
add_tax(100, 0.05)           # 105.0   positional: matched by order
add_tax(price=100, rate=0.2) # 120.0   keyword: matched by name, clearer
```
Parameters with defaults must come after those without. Keyword arguments make calls with many options readable, which is exactly how pandas and scikit-learn functions are used (`df.sort_values("price", ascending=False)`).

## 4. Returning several values
```python
def min_max(values):
    return min(values), max(values)    # actually returns one tuple

low, high = min_max([7, 3, 9])         # unpack it (Day 5): low=3, high=9
```

## 5. Docstrings: documenting what a function does
```python
def to_celsius(fahrenheit):
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9

help(to_celsius)               # shows the docstring
```
A one-line docstring right under `def` tells future-you what goes in and what comes out.

## 6. Scope: variables inside a function stay inside
```python
def count_valid(readings):
    valid = 0                  # local: only exists while the function runs
    for r in readings:
        if r is not None:
            valid += 1
    return valid

count_valid([1, None, 3])      # 2
# print(valid)                 # NameError: `valid` doesn't exist out here
```
Pass data **in** through parameters and get results **out** with `return`. Avoid functions that secretly read or change variables outside themselves; they are hard to test and reuse.

## 7. Functions are values too
```python
def double(x):
    return x * 2

def apply_to_all(func, values):        # takes another function as an argument
    result = []
    for v in values:
        result.append(func(v))
    return result

apply_to_all(double, [1, 2, 3])        # [2, 4, 6]
apply_to_all(to_celsius, [32, 212])    # [0.0, 100.0]
sorted(["bo", "Ana", "cy"], key=str.lower)   # built-ins accept functions too
```
Passing a function by name (no parentheses) is how pandas' `.apply()` and `sorted(key=...)` work.

## Key takeaways
- `def name(params):` defines a function, and calling `name(args)` runs it.
- `return` sends a value back (and exits); without it the function returns `None`.
- Default values make parameters optional; keyword arguments make calls readable.
- Return several values as a tuple and unpack them: `low, high = min_max(data)`.
- Add a docstring, keep variables local, and pass data in and out explicitly.
- Functions can be passed to other functions, the idea behind `sorted(key=...)` and pandas `.apply()`.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
