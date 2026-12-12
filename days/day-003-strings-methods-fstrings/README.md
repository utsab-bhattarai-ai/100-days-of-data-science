# Day 3 — Strings, String Methods & f-strings

**Phase 1: Python Fundamentals** · Level: absolute beginner

## Why this matters for data science
Real data is full of text: names, categories, emails, dates and numbers stored as text.
Before you can count, group or convert anything, you usually have to clean strings — trim spaces, fix capitalisation, split fields apart.
Yesterday you cleaned `"$1,299.50"` with `.replace()`; today you meet the full toolkit.

## 1. Creating strings, length and joining
```python
city = "Kathmandu"
quote = 'single quotes work too'
len(city)              # 9
"data" + " " + "science"   # 'data science'
"-" * 10               # '----------'
```

## 2. Indexing and slicing
Positions start at 0; negative positions count from the end.
```python
code = "NP-2026-KTM"
code[0]        # 'N'
code[-1]       # 'M'
code[3:7]      # '2026'   (start included, end excluded)
code[:2]       # 'NP'
code[-3:]      # 'KTM'
```
Strings are **immutable**: methods return a *new* string, so save the result (`name = name.strip()`).

## 3. Cleaning methods
```python
raw = "   aLiCe SMITH  "
raw.strip()            # 'aLiCe SMITH'   (also .lstrip(), .rstrip())
raw.strip().lower()    # 'alice smith'
raw.strip().upper()    # 'ALICE SMITH'
raw.strip().title()    # 'Alice Smith'
"N/A".replace("N/A", "")   # ''
```
Methods can be **chained**: each one works on the result of the previous one.

## 4. Searching and checking
```python
email = "maya@example.com"
"@" in email                 # True
email.find("@")              # 4   (-1 if not found)
email.count("a")             # 3
email.endswith(".com")       # True
"2026".isdigit()             # True — safe to int()
"12.5".isdigit()             # False — the dot is not a digit
```

## 5. Splitting and joining
`split()` turns one string into a list of pieces; `join()` glues pieces back together.
```python
row = "2026-12-12,Pokhara,23.5"
date, city, temp = row.split(",")   # three strings
float(temp)                         # 23.5
"2026-12-12".split("-")             # ['2026', '12', '12']
" | ".join(["a", "b", "c"])          # 'a | b | c'
```
(You will study lists properly tomorrow — for now just know `split()` hands you the parts.)

## 6. f-strings and formatting
Put expressions in `{}` and add a format spec after `:`.
```python
mean, n, rate = 1234.5678, 42, 0.0731
f"Mean: {mean:.2f}"        # 'Mean: 1234.57'
f"Big: {1250000:,}"         # 'Big: 1,250,000'
f"Rate: {rate:.1%}"         # 'Rate: 7.3%'
f"|{'left':<8}|{'right':>8}|"   # aligned columns
f"{n=}"                      # 'n=42' — handy for debugging
```

## Key takeaways
- Index from 0; slices are `[start:end]` with the end excluded.
- Strings never change in place — assign the cleaned result.
- `strip()`, `lower()`, `replace()` fix most messy text; chain them.
- `split()` breaks a record into fields; `join()` builds one back.
- f-strings with `:.2f`, `:,` and `:.1%` make numbers readable.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
