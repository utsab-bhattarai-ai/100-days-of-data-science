"""Day 9 — Solutions.

Run:  python days/day-009-functions-arguments-return-values/solutions.py
"""

# Exercise 1
def km_to_miles(km):
    """Convert kilometres to miles, rounded to 2 decimals."""
    return round(km * 0.621371, 2)


print(km_to_miles(5))                  # 3.11
print(km_to_miles(42.195))             # 26.22


# Exercise 2
def percent_change(old, new):
    """Return the % change from old to new, or None if old is 0."""
    if old == 0:
        return None                    # early exit avoids ZeroDivisionError
    return round((new - old) / old * 100, 1)


print(percent_change(200, 250))        # 25.0
print(percent_change(80, 60))          # -25.0
print(percent_change(0, 10))           # None


# Exercise 3
def describe(values, decimals=2):
    """Return (mean, min, max) with the mean rounded to `decimals` places."""
    mean = round(sum(values) / len(values), decimals)
    return mean, min(values), max(values)


exam_scores = [72, 90, 55, 68, 81, 64, 70]
mean, low, high = describe(exam_scores)
print(f"mean={mean}, min={low}, max={high}")          # mean=71.43, min=55, max=90
mean, low, high = describe(exam_scores, decimals=0)
print(f"mean={mean}, min={low}, max={high}")          # mean=71.0, min=55, max=90


# Exercise 4
def count_above(values, threshold):
    """Count values strictly greater than threshold, ignoring None."""
    count = 0
    for v in values:
        if v is None:
            continue
        if v > threshold:
            count += 1
    return count


readings = [18.5, 31.2, None, 24.0, 29.9, None, 35.4, 22.1]
print("above 30.0:", count_above(readings, 30.0))    # 2
print("above 20.0:", count_above(readings, 20.0))    # 5


# Exercise 5 (challenge)
def clean_name(raw):
    """Strip surrounding spaces and convert to Title Case."""
    return raw.strip().title()


def parse_amount(raw):
    """Turn text like '$1,250.50' into 1250.5; return None for empty text."""
    text = raw.replace("$", "").replace(",", "").strip()
    if text == "":
        return None
    return float(text)


def clean_records(records, name_fn, amount_fn):
    """Apply name_fn and amount_fn to each (name, amount) record.

    Records whose cleaned amount is None are skipped.
    """
    cleaned = []
    for name, amount in records:
        value = amount_fn(amount)
        if value is None:
            continue
        cleaned.append((name_fn(name), value))
    return cleaned


raw_records = [
    ("  ana silva ", "$1,250.50"),
    ("BO CHEN", "$89.99"),
    ("dee  ", ""),
    ("cy okafor", "$2,000"),
]
cleaned = clean_records(raw_records, clean_name, parse_amount)  # pass functions by name
print(cleaned)
total = 0
for _, amount in cleaned:
    total += amount
print("total:", round(total, 2))       # 3340.49
