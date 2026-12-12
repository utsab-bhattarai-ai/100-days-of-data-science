"""Day 3 — Strings, string methods & f-strings.

Run:  python days/day-003-strings-methods-fstrings/lesson.py
"""

# --- 1. Creating strings, length and joining --------------------------------
city = "Kathmandu"
print("City:", city, "| length:", len(city))
print("Concatenation:", "data" + " " + "science")
print("Repetition:   ", "-" * 20)

# --- 2. Indexing and slicing -------------------------------------------------
code = "NP-2026-KTM"          # country - year - city code
print("\nProduct code:", code)
print("First char  code[0]  :", code[0])
print("Last char   code[-1] :", code[-1])
print("Year        code[3:7]:", code[3:7])
print("Country     code[:2] :", code[:2])
print("City        code[-3:]:", code[-3:])

# Strings are immutable: methods return a NEW string.
name = "  maya  "
name.strip()                  # result thrown away!
print(f"Still padded: '{name}'")
name = name.strip()           # save the result
print(f"Cleaned:      '{name}'")

# --- 3. Cleaning methods -----------------------------------------------------
raw = "   aLiCe SMITH  "
print("\nRaw:     ", repr(raw))
print("strip(): ", repr(raw.strip()))
print("lower(): ", raw.strip().lower())
print("upper(): ", raw.strip().upper())
print("title(): ", raw.strip().title())

# A messy category column often has the same value written many ways:
v1, v2, v3 = " Electronics", "ELECTRONICS ", "electronics"
print("Standardised:", v1.strip().lower(), v2.strip().lower(), v3.strip().lower())
print("All equal?", v1.strip().lower() == v2.strip().lower() == v3.strip().lower())

# Replacing placeholders for missing data
missing = "N/A"
print("Missing value replaced:", repr(missing.replace("N/A", "")))

# --- 4. Searching and checking ----------------------------------------------
email = "maya@example.com"
print("\nEmail:", email)
print("Contains '@'?  ", "@" in email)
print("Position of @: ", email.find("@"))
print("Username:      ", email[:email.find("@")])
print("Domain:        ", email[email.find("@") + 1:])
print("Count of 'a':  ", email.count("a"))
print("Ends with .com?", email.endswith(".com"))
print("'2026'.isdigit():", "2026".isdigit())
print("'12.5'.isdigit():", "12.5".isdigit(), "<- the dot is not a digit")

# --- 5. Splitting and joining -----------------------------------------------
row = "2026-12-12,Pokhara,23.5"      # one line from a CSV file
date, place, temp = row.split(",")   # unpack the three fields
print("\nDate:", date, "| Place:", place, "| Temp:", float(temp) + 0.5, "(+0.5 to show it's a number)")
year, month, day = date.split("-")
print("Year as int:", int(year))
print("Joined back with ' | ':", " | ".join([date, place, temp]))
print("split() with no argument splits on any whitespace:", "  big   data  ".split())

# --- 6. f-strings and formatting --------------------------------------------
mean, n, rate = 1234.5678, 42, 0.0731
print(f"\nMean (2 dp):      {mean:.2f}")
print(f"Thousands sep:    {1250000:,}")
print(f"Both:             {9876543.219:,.2f}")
print(f"Percentage:       {rate:.1%}")
print(f"Debug form:       {n=}")

# Aligned mini-report: < left, > right, ^ centre, number = width
print()
print(f"{'City':<10}{'Sales':>10}{'Share':>8}")
print(f"{'Kathmandu':<10}{15230.5:>10,.1f}{0.512:>8.1%}")
print(f"{'Pokhara':<10}{9120.0:>10,.1f}{0.307:>8.1%}")
print(f"{'Lalitpur':<10}{5400.0:>10,.1f}{0.181:>8.1%}")
