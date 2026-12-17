"""Day 7 — Conditionals (if / elif / else).

Run:  python days/day-007-conditionals/lesson.py
"""

# --- 1. Comparisons give booleans --------------------------------------------
temp = 31.5
print("temp > 30:", temp > 30)
print("temp == 30:", temp == 30)          # == compares, = assigns
print("temp != 30:", temp != 30)
print("'a' < 'b':", "a" < "b")            # strings compare alphabetically
print("type of (temp > 30):", type(temp > 30).__name__)

# --- 2. if and else -----------------------------------------------------------
print()
if temp > 30:
    print(f"{temp}°C -> Heat warning")    # runs only when the condition is True
else:
    print(f"{temp}°C -> Normal")

rainfall_mm = 0
if rainfall_mm > 50:                      # no else: nothing happens when False
    print("Flood alert!")
print("(no flood alert printed, because rainfall_mm > 50 is False)")

# --- 3. elif chains: binning values ------------------------------------------
print()
bmi = 27.3
if bmi < 18.5:
    category = "underweight"
elif bmi < 25:                            # we already know bmi >= 18.5 here
    category = "normal"
elif bmi < 30:
    category = "overweight"
else:
    category = "obese"
print(f"BMI {bmi} -> {category}")

# Order matters: with the checks in the wrong order, the first True branch wins.
healthy_bmi = 22.0
if healthy_bmi < 30:
    wrong = "overweight"                  # 22.0 < 30 is True, so Python stops here...
elif healthy_bmi < 25:
    wrong = "normal"                      # ...and this branch is never reached!
else:
    wrong = "obese"
print(f"wrong order labels BMI {healthy_bmi} as: {wrong}")

# --- 4. Combining conditions: and, or, not -----------------------------------
print()
age, income, city = 34, 52_000, "Lalitpur"
print("age >= 18 and income > 30_000:", age >= 18 and income > 30_000)
print("age < 18 or age > 65:", age < 18 or age > 65)
print("not (age < 18):", not (age < 18))
print("18 <= age < 65:", 18 <= age < 65)          # chained comparison
print("city in {...}:", city in {"Kathmandu", "Lalitpur"})

if 18 <= age < 65 and income > 30_000:
    print("Eligible for the standard loan")

# Short-circuit: the right side is skipped when the left side already decides
reading = None
safe = reading is not None and reading > 0       # reading > 0 is never evaluated
print("reading is not None and reading > 0:", safe)

# --- 5. Truthiness and None --------------------------------------------------
print()
print("bool([]):", bool([]), "| bool([3]):", bool([3]))
print("bool(''):", bool(""), "| bool('x'):", bool("x"))
print("bool(0):", bool(0), "| bool(None):", bool(None), "| bool({}):", bool({}))

values = []
if values:
    print("average:", sum(values) / len(values))
else:
    print("No data, so no average (and no ZeroDivisionError)")

values = [12, 15, 9]
if values:
    print("average:", round(sum(values) / len(values), 2))

reading = 0                               # a real reading of zero...
if not reading:
    print("`not reading` is True for 0 -> would wrongly treat 0 as missing")
if reading is None:
    print("missing")
else:
    print("`reading is None` is False -> 0 is a valid value")

# --- 6. One-line conditional expressions ------------------------------------
print()
score = 72
label = "pass" if score >= 50 else "fail"
print(f"score {score} -> {label}")
discount = 0.1 if income > 50_000 else 0.0
print("discount:", discount)
