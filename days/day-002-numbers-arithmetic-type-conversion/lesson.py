"""Day 2 — Numbers, arithmetic & type conversion.

Run:  python days/day-002-numbers-arithmetic-type-conversion/lesson.py
"""
import math

# --- 1. Arithmetic operators ------------------------------------------------
print("7 + 2  =", 7 + 2)
print("7 - 2  =", 7 - 2)
print("7 * 2  =", 7 * 2)
print("7 / 2  =", 7 / 2, "  <- '/' always gives a float")
print("7 // 2 =", 7 // 2, "    <- floor division")
print("7 % 2  =", 7 % 2, "    <- remainder")
print("2 ** 3 =", 2 ** 3, "    <- power")

# Monthly sales for one shop
jan, feb, mar = 1250, 980, 1430
total_sales = jan + feb + mar
average_sales = total_sales / 3
print(f"\nTotal Q1 sales: {total_sales}, average per month: {average_sales}")

# Splitting with // and %: 130 minutes of video watch time
minutes = 130
print(f"{minutes} minutes = {minutes // 60} h {minutes % 60} min")

# --- 2. Order of operations -------------------------------------------------
old_users, new_users = 800, 1000
growth_pct = (new_users - old_users) / old_users * 100
print(f"\nUser growth: {growth_pct}%")
print("Without brackets:", new_users - old_users / old_users * 100, "(wrong!)")

# --- 3. Augmented assignment ------------------------------------------------
running_total = 0
running_total += jan
running_total += feb
running_total += mar
print("\nRunning total with += :", running_total)

price = 200
price *= 0.9  # apply a 10% discount
print("Price after 10% discount:", price)

# --- 4. Built-in helpers and the math module --------------------------------
temperatures = [21.456, 19.2, 24.9, 18.75]
print("\nround(21.456, 1) =", round(21.456, 1))
print("abs(-12)         =", abs(-12))
print("min / max        =", min(temperatures), "/", max(temperatures))
print("sum              =", round(sum(temperatures), 2))
print("mean             =", round(sum(temperatures) / len(temperatures), 2))

print("math.sqrt(16)    =", math.sqrt(16))
print("math.floor(2.7)  =", math.floor(2.7))
print("math.ceil(2.1)   =", math.ceil(2.1))
print("math.log10(1000) =", math.log10(1000))

# --- 5. Float precision -----------------------------------------------------
print("\n0.1 + 0.2 =", 0.1 + 0.2)
print("0.1 + 0.2 == 0.3 ?", 0.1 + 0.2 == 0.3)
print("math.isclose(0.1 + 0.2, 0.3) ?", math.isclose(0.1 + 0.2, 0.3))

# --- 6. Type conversion in practice -----------------------------------------
raw_price = "$1,299.50"  # as scraped from a web page
clean_price = float(raw_price.replace("$", "").replace(",", ""))
print("\nCleaned price:", clean_price, type(clean_price).__name__)

print('int("42")         =', int("42"))
print('int(float("3.0")) =', int(float("3.0")))
print("int(9.99)         =", int(9.99), "(truncates)")
print("round(9.99)       =", round(9.99), "(rounds)")

# Mixing types
print("3 + 2.5 =", 3 + 2.5, "->", type(3 + 2.5).__name__)
quantity_text = "5"
try:
    quantity_text + 5
except TypeError as err:
    print('"5" + 5 fails:', err)
print('int("5") + 5 =', int(quantity_text) + 5)
