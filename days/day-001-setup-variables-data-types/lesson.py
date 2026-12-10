"""Day 1 — Setup, print, variables & basic data types.

Run:  python days/day-001-setup-variables-data-types/lesson.py
"""

# --- 1. print ---------------------------------------------------------------
print("Hello, Data Science!")
print("Rows:", 150, "Columns:", 5)

# --- 2. Variables -----------------------------------------------------------
dataset_name = "iris"
num_rows = 150
avg_petal_length = 3.76
has_missing_values = False
target_column = None  # not decided yet

print("\nDataset:", dataset_name)
print("Rows:", num_rows)

# --- 3. Data types ----------------------------------------------------------
print("\nTypes of each variable:")
for name, value in [
    ("dataset_name", dataset_name),
    ("num_rows", num_rows),
    ("avg_petal_length", avg_petal_length),
    ("has_missing_values", has_missing_values),
    ("target_column", target_column),
]:
    print(f"  {name:<20} = {value!r:<8} -> {type(value).__name__}")

# --- 4. Type conversion -----------------------------------------------------
# Values read from a CSV file arrive as strings:
raw_age = "25"
raw_price = "19.99"

age = int(raw_age)
price = float(raw_price)

print("\nConverted:", age + 1, "and", round(price * 2, 2))
print("str(100) + '%' =", str(100) + "%")

# Truthiness: these all count as False
print("\nFalsy values:", bool(0), bool(""), bool(None), bool(0.0))
print("Truthy values:", bool(1), bool("data"), bool(-3.5))

# --- 5. A tiny "record" -----------------------------------------------------
customer_name = "Sita"
customer_age = 29
monthly_spend = 120.50
is_active = True

print(
    f"\nCustomer {customer_name} (age {customer_age}) spends "
    f"${monthly_spend:.2f}/month. Active: {is_active}"
)
