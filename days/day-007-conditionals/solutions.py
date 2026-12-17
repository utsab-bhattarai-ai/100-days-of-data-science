"""Day 7 — Solutions.

Run:  python days/day-007-conditionals/solutions.py
"""

# Exercise 1
temp = 22
if temp > 30:
    print("hot")
elif temp < 10:
    print("cold")
else:
    print("mild")                      # mild

# Exercise 2
score = 78
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
elif score >= 40:
    grade = "D"
else:
    grade = "F"
print(f"Score {score} -> grade {grade}")   # Score 78 -> grade B

# Exercise 3
# None must be checked first: `None < -40` would raise a TypeError.
reading = 0
if reading is None:
    print("missing")
elif reading < -40 or reading > 60:    # or: not (-40 <= reading <= 60)
    print("out of range")
else:
    print("ok")                        # ok (0 is a valid reading)

# Exercise 4
n = 7
parity = "even" if n % 2 == 0 else "odd"
print(parity)                          # odd

values = []
print(round(sum(values) / len(values), 2) if values else "no data")   # no data

# Exercise 5
applicant = {"name": "Asha", "age": 29, "income": 120_000, "credit_score": 720}
if applicant["age"] < 21 or applicant["credit_score"] < 550:
    decision = "rejected"
elif applicant["income"] >= 40_000 and applicant["credit_score"] >= 700:
    decision = "approved"
else:
    decision = "review"
print(f"{applicant['name']}: {decision}")          # Asha: approved
if decision == "approved" and applicant["income"] > 100_000:
    print("eligible for premium card")
