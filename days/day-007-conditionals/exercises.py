"""Day 7 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-007-conditionals/exercises.py
"""

# Exercise 1: Print "hot" if temp is above 30, "cold" if it is below 10,
#   and "mild" otherwise. Try changing temp to 35 and 5 to test every branch.
#   Expected (temp = 22): mild
temp = 22
# TODO

# Exercise 2: Turn an exam score (0–100) into a letter grade:
#   90 and above -> "A", 75–89 -> "B", 60–74 -> "C", 40–59 -> "D", below 40 -> "F".
#   Store it in `grade` and print it with an f-string.
#   Expected (score = 78): Score 78 -> grade B
score = 78
# TODO

# Exercise 3: Validate a sensor reading. Print:
#   "missing"      if reading is None
#   "out of range" if it is below -40 or above 60
#   "ok"           otherwise
#   Careful: test for None FIRST (why?), and remember that 0 is a valid reading.
#   Expected for reading = 0: ok
#   (also try None and 75: missing, out of range)
reading = 0
# TODO

# Exercise 4: Using one-line conditional expressions:
#   1. Set `parity` to "even" or "odd" for n, and print it.
#   2. Print the average of `values` rounded to 2 decimals, or the text
#      "no data" if the list is empty. (Use truthiness: no len(values) == 0.)
#   Expected:
#   odd
#   no data
n = 7
values = []
# TODO

# Exercise 5 (challenge): Loan screening. An applicant is
#   - "rejected"  if they are under 21, OR their credit_score is below 550
#   - "approved"  if their income is at least 40_000 AND credit_score is 700+
#   - "review"    in every other case
#   If they are approved AND their income is over 100_000, also print
#   "eligible for premium card".
#   Print f"{name}: {decision}". Then change the applicant's values to test
#   all three decisions.
#   Expected:
#   Asha: approved
#   eligible for premium card
applicant = {"name": "Asha", "age": 29, "income": 120_000, "credit_score": 720}
# TODO
