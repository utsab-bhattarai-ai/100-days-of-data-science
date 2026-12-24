"""Day 11 — Error handling (try / except).

Run:  python days/day-011-error-handling/lesson.py
"""

# --- 1. What an exception looks like --------------------------------------------
# Uncommented, the next line would stop the script with a traceback:
# float("N/A")     # ValueError: could not convert string to float: 'N/A'

# Trigger the common exceptions one by one, catching each so the lesson goes on.
print("Common exceptions:")
try:
    float("N/A")                 # right type (str), but not a number
except ValueError as err:
    print("  ValueError       :", err)

try:
    float(None)                  # wrong type altogether
except TypeError as err:
    print("  TypeError        :", err)

try:
    {"name": "pen"}["price"]     # key is missing
except KeyError as err:
    print("  KeyError         :", err)

try:
    [1, 2, 3][99]                # position doesn't exist
except IndexError as err:
    print("  IndexError       :", err)

try:
    sum([]) / len([])            # mean of an empty list
except ZeroDivisionError as err:
    print("  ZeroDivisionError:", err)


# --- 2. Catching an exception with try / except ---------------------------------
def to_float(text):
    """Convert text to a float, or return None if it isn't a number."""
    try:
        return float(text)       # code that might fail
    except ValueError:
        return None              # runs only if a ValueError happened


raw_prices = ["19.99", "N/A", "5", ""]
prices = [to_float(x) for x in raw_prices]        # comprehension from Day 10
print()
print("raw prices  :", raw_prices)
print("converted   :", prices)
print("valid prices:", [p for p in prices if p is not None])


# --- 3. Handling different errors, and reading the message ----------------------
def price_of(row):
    """Return the price in a row, or a description of what is wrong."""
    try:
        return float(row["price"])
    except KeyError:
        return "no price field"
    except (ValueError, TypeError) as err:        # several types in a tuple
        return f"bad price: {err}"


rows = [
    {"name": "pen", "price": "1.50"},
    {"name": "book"},                             # KeyError
    {"name": "mug", "price": "six"},              # ValueError
    {"name": "bag", "price": None},               # TypeError
]
print()
for row in rows:
    print(f"{row['name']:<5}->", price_of(row))


# --- 4. else and finally --------------------------------------------------------
print()
for text in ["42", "forty-two"]:
    try:
        value = float(text)
    except ValueError:
        print(f"{text!r}: could not convert")
    else:
        print(f"{text!r}: converted to {value}")  # only if no error happened
    finally:
        print("   finished with", repr(text))     # always runs


# --- 5. Don't silence everything ------------------------------------------------
sales = [10, 20, 30]
try:
    total = sum(slaes)           # typo on purpose! raises NameError
except:                          # BAD: a bare except hides our own bug
    total = 0
print()
print("total with bare except:", total, "(wrong! the typo was hidden)")

# With a specific exception the NameError would NOT be caught, so you would see
# the typo immediately. Here is the correct line:
print("total without the typo:", sum(sales))


# --- 6. Raising your own errors -------------------------------------------------
def mean(values):
    """Return the mean of a non-empty list."""
    if not values:
        raise ValueError("mean() needs at least one value")
    return sum(values) / len(values)


print()
print("mean of sales:", mean(sales))
try:
    mean([])
except ValueError as err:
    print("mean of []   : error ->", err)


# --- 7. Pattern: clean the good rows, record the bad ones -----------------------
raw = ["12.5", "oops", "7", ""]
clean, errors = [], []
for i, text in enumerate(raw):
    try:                                          # inside the loop, so one bad
        value = float(text)                       # value doesn't stop the rest
    except ValueError as err:
        errors.append((i, str(err)))              # what failed, and where
    else:
        clean.append(value)

print()
print(f"kept {len(clean)}, rejected {len(errors)}")
print("clean values:", clean)
for position, message in errors:
    print(f"  position {position}: {message}")
print("mean of clean values:", mean(clean))
