"""Day 3 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-003-strings-methods-fstrings/exercises.py
"""

# Exercise 1: Clean this customer name so it prints as "Ram Bahadur Thapa".
raw_name = "   rAM bahadur THAPA   "
# TODO: clean_name = ...
# TODO: print(clean_name)

# Exercise 2: From the order ID below, use slicing to extract and print
#   the store code ("KTM"), the year ("2026") and the order number ("00451").
#   Then convert the order number to an int and print it (expected: 451).
order_id = "KTM-2026-00451"
# TODO

# Exercise 3: Split this email into username and domain, then print
#   "user: sita.k | domain: datamail.org". Also print whether the domain
#   ends with ".org".
email = "Sita.K@DataMail.org"   # hint: lower-case it first
# TODO

# Exercise 4: This is one line from a CSV file of sales.
#   Split it into product, quantity and price, convert the numbers,
#   and print: "Notebook x 12 = Rs 1,530.00"
csv_line = "Notebook,12,127.5"
# TODO

# Exercise 5 (challenge): A survey answer arrived as messy text.
#   1. Remove the surrounding spaces and the "%" sign, convert to a float
#      and turn it into a proportion (e.g. 64.5 -> 0.645).
#   2. Clean the region (strip, title case) and the respondent count
#      (remove the commas, convert to int).
#   3. Print one aligned line exactly like:
#      "Region: Gandaki  | Respondents:  1,204 | Yes: 64.5%"
#      (region padded to width 9, respondents right-aligned in width 6
#       with a thousands separator, the share formatted with :.1%)
raw_share = "  64.5% "
raw_region = "  gANDAKI "
raw_count = "1,204"
# TODO
