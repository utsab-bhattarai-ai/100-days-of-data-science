"""Day 9 — Functions, arguments & return values.

Run:  python days/day-009-functions-arguments-return-values/lesson.py
"""

# --- 1. Defining and calling a function ----------------------------------------
def greet(name):
    """Print a friendly greeting."""
    print(f"Hello, {name}!")


greet("Ana")                              # the body runs only when called
greet("Bo")                               # ...and can be reused


# --- 2. return: sending a value back -------------------------------------------
def mean(values):
    """Return the arithmetic mean of a list of numbers."""
    total = 0
    for v in values:                      # Day 8's accumulator pattern
        total += v
    return total / len(values)


prices = [12.5, 8.0, 15.25, 9.75]
avg = mean(prices)                        # the result is stored, not just shown
print(f"\nmean price = {avg:.2f}")
print("mean of two columns:", mean([1, 2, 3]), "and", mean([10, 20]))


def no_return():
    x = 1 + 1                             # computes something but returns nothing


print("A function without return gives:", no_return())   # None


def safe_divide(a, b):
    """Divide a by b, or return None when b is zero."""
    if b == 0:
        return None                       # early exit
    return a / b


print("safe_divide(10, 4) =", safe_divide(10, 4))
print("safe_divide(10, 0) =", safe_divide(10, 0))


# --- 3. Parameters: positional, keyword and default values -----------------------
def add_tax(price, rate=0.13):
    """Return price including tax, rounded to cents. Default rate is 13%."""
    return round(price * (1 + rate), 2)


print()
print("add_tax(100)               ->", add_tax(100))                # default rate
print("add_tax(100, 0.05)         ->", add_tax(100, 0.05))          # positional
print("add_tax(price=100, rate=0.2) ->", add_tax(price=100, rate=0.2))  # keyword
print("add_tax(rate=0.2, price=100) ->", add_tax(rate=0.2, price=100))  # order free


# --- 4. Returning several values ---------------------------------------------------
def min_max(values):
    """Return the smallest and largest value as a tuple."""
    return min(values), max(values)


low, high = min_max([7, 3, 9, 4])         # tuple unpacking (Day 5)
print(f"\nlow={low}, high={high}, range={high - low}")


def summarize(values):
    """Return count, mean, min and max of a list of numbers."""
    lo, hi = min_max(values)              # functions can call other functions
    return len(values), mean(values), lo, hi


n, m, lo, hi = summarize(prices)
print(f"n={n}, mean={m:.2f}, min={lo}, max={hi}")


# --- 5. Docstrings -----------------------------------------------------------------
def to_celsius(fahrenheit):
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


print("\nDocstring of to_celsius:", to_celsius.__doc__)
print("98.6 F =", round(to_celsius(98.6), 1), "C")


# --- 6. Scope: local variables stay inside --------------------------------------------
def count_valid(readings):
    """Count readings that are not None."""
    valid = 0                             # local variable
    for r in readings:
        if r is not None:
            valid += 1
    return valid


print("\nvalid readings:", count_valid([21.5, None, 22.1, None, 23.0]))
try:
    print(valid)                          # noqa: F821, does not exist out here
except NameError as err:
    print("Outside the function:", err)


# --- 7. Functions are values too -----------------------------------------------------
def double(x):
    return x * 2


def apply_to_all(func, values):
    """Call func on every value and return the list of results."""
    result = []
    for v in values:
        result.append(func(v))
    return result


print()
print("apply_to_all(double, [1, 2, 3])     ->", apply_to_all(double, [1, 2, 3]))
print("apply_to_all(to_celsius, [32, 212]) ->", apply_to_all(to_celsius, [32, 212]))
print("sorted with key=str.lower           ->", sorted(["bo", "Ana", "cy"], key=str.lower))

# sorted() can use our own function as the key: sort products by price.
products = [("pen", 1.5), ("book", 12.0), ("mug", 6.25)]


def by_price(item):
    return item[1]


print("products by price                   ->", sorted(products, key=by_price))
