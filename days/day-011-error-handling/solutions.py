"""Day 11 — Solutions.

Run:  python days/day-011-error-handling/solutions.py
"""

# Exercise 1
raw_ages = ["34", "unknown", "27", "", "51"]


def to_int(text):
    """Convert text to an int, or return None if it isn't a whole number."""
    try:
        return int(text)
    except ValueError:
        return None


print([to_int(a) for a in raw_ages])   # [34, None, 27, None, 51]


# Exercise 2
scores = {"Ana": [78, 85, 82], "Bo": []}


def average_score(scores, name):
    """Return a student's average score, or a message if there isn't one."""
    try:
        values = scores[name]                         # may raise KeyError
        return round(sum(values) / len(values), 1)    # may divide by zero
    except KeyError:
        return "unknown student"
    except ZeroDivisionError:
        return "no scores yet"


for name in ["Ana", "Bo", "Zed"]:
    print(f"{name}: {average_score(scores, name)}")


# Exercise 3
percentages = [45, 120, 100, -5]


def check_percentage(value):
    """Return value if it is a valid percentage, otherwise raise ValueError."""
    if not 0 <= value <= 100:
        raise ValueError(f"{value} is not between 0 and 100")
    return value


for p in percentages:
    try:
        checked = check_percentage(p)
    except ValueError as err:
        print("error:", err)
    else:
        print("ok:", checked)


# Exercise 4
log = ["Kathmandu,18.5", "Delhi,n/a", "Osaka,24.0", "Tokyo", "Pokhara,21.3"]
clean, rejected = [], []
for line in log:
    try:
        city, temp = line.split(",")   # "Tokyo" fails here: only one part
        temp = float(temp)             # "n/a" fails here
    except ValueError:
        rejected.append(line)
    else:
        clean.append((city, temp))

print("clean:", clean)
print("rejected:", rejected)           # ['Delhi,n/a', 'Tokyo']


# Exercise 5 (challenge)
orders = [
    {"id": 1, "price": "1.50", "qty": "2"},
    {"id": 2, "price": "free", "qty": "1"},
    {"id": 3, "qty": "4"},
    {"id": 4, "price": "12.00", "qty": "2"},
    {"id": 5, "price": None, "qty": "1"},
    {"id": 6, "price": "6.25", "qty": "0"},
]


# a) convert, validate, compute
def order_total(order):
    """Return price * qty for one order; raise an error if it is invalid."""
    price = float(order["price"])
    qty = int(order["qty"])
    if qty < 1:
        raise ValueError("quantity must be at least 1")
    return price * qty


# b) add up the good orders, count the bad ones by exception type
revenue = 0
error_counts = {}
for order in orders:
    try:
        total = order_total(order)
    except (KeyError, TypeError, ValueError) as err:
        kind = type(err).__name__
        error_counts[kind] = error_counts.get(kind, 0) + 1
    else:
        revenue += total

# c) always report how much data was rejected
n_bad = sum(error_counts.values())
print("revenue:", revenue)             # 27.0
print("errors:", error_counts)         # {'ValueError': 2, 'KeyError': 1, 'TypeError': 1}
print(f"rejected: {n_bad} of {len(orders)} ({n_bad / len(orders):.0%})")   # 4 of 6 (67%)
