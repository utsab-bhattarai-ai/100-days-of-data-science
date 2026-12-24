# Day 11 — Error handling (`try` / `except`)

**Phase 1: Python Fundamentals** · Level: beginner

## Why this matters for data science
Real data is messy. A price column contains `"N/A"`, a sensor sends an empty string, a record is missing a field. With what you know so far, one bad value out of 10,000 stops your whole script.
**Error handling** lets you decide what happens instead: skip the value, replace it, or stop with a clear message. The goal is not to hide problems but to deal with the ones you expect, and to keep count of them.

## 1. What an exception looks like
```python
float("N/A")     # ValueError: could not convert string to float: 'N/A'
```
When Python can't carry on, it *raises an exception* and prints a traceback. Read tracebacks **from the bottom up**: the last line gives the error type and message, the lines above show where it happened.

| Exception | Typical cause |
|-----------|---------------|
| `ValueError` | right type, bad value: `float("N/A")` |
| `TypeError` | wrong type: `float(None)`, `"5" + 3` |
| `KeyError` | missing dictionary key: `row["price"]` |
| `IndexError` | list position doesn't exist: `values[99]` |
| `ZeroDivisionError` | dividing by zero, e.g. the mean of an empty list |

## 2. Catching an exception with `try` / `except`
```python
def to_float(text):
    """Convert text to a float, or return None if it isn't a number."""
    try:
        return float(text)      # code that might fail
    except ValueError:
        return None             # runs only if a ValueError happened

to_float("19.99")   # 19.99
to_float("N/A")     # None
```
As soon as a line in `try` fails, Python jumps to the matching `except`. If nothing fails, `except` is skipped.

It combines nicely with yesterday's comprehensions:
```python
raw = ["19.99", "N/A", "5", ""]
prices = [to_float(x) for x in raw]     # [19.99, None, 5.0, None]
```

## 3. Handling different errors, and reading the message
```python
def price_of(row):
    try:
        return float(row["price"])
    except KeyError:
        return "no price field"
    except (ValueError, TypeError) as err:   # several types in a tuple
        return f"bad price: {err}"           # `err` holds the message
```
Python checks the `except` blocks in order and runs the first match. `as err` gives you the exception object, which is useful for logging.

## 4. `else` and `finally`
```python
try:
    value = float("42")
except ValueError:
    print("could not convert")
else:
    print("converted:", value)   # only if NO error happened
finally:
    print("done")                # always runs, error or not
```
Keep only the risky line inside `try` and put the follow-up work in `else`. Use `finally` for clean-up, such as closing a connection.

## 5. Don't silence everything
```python
try:
    total = sum(pricse)    # typo!
except:                    # BAD: also hides the NameError from the typo
    total = 0
```
A bare `except:` catches *everything*, including your own bugs, and gives you a wrong answer with no warning. Name the specific exceptions you expect and let the rest crash loudly.

## 6. Raising your own errors
```python
def mean(values):
    """Return the mean of a non-empty list."""
    if not values:
        raise ValueError("mean() needs at least one value")
    return sum(values) / len(values)
```
`raise` stops the function and reports the problem to the caller. A clear message at the source is much easier to debug than a strange number ten steps later.

## 7. Pattern: clean the good rows, record the bad ones
```python
raw = ["12.5", "oops", "7", ""]
clean, errors = [], []
for i, text in enumerate(raw):
    try:
        value = float(text)
    except ValueError as err:
        errors.append((i, str(err)))   # remember what failed and where
    else:
        clean.append(value)

print(f"kept {len(clean)}, rejected {len(errors)}")   # kept 2, rejected 2
```
Because `try` is *inside* the loop, one bad value doesn't stop the others. Always report how much you rejected: losing 2 rows is fine, losing half your data is not.

## Key takeaways
- Read tracebacks from the bottom: error type and message first, then the location.
- `try` holds the risky code; `except SomeError` says what to do if it fails.
- `else` runs only on success; `finally` always runs.
- Catch specific exceptions; a bare `except:` hides bugs.
- Use `raise ValueError("clear message")` to reject bad input early.
- When cleaning data, put `try` inside the loop and record what you skipped.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
