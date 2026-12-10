"""Day 1 — Solutions. Try exercises.py on your own first!"""

# Exercise 1
name = "Utsab"
age = 24
height_m = 1.72
is_student = True
print(name, age, height_m, is_student)

# Exercise 2
print(type(name), type(age), type(height_m), type(is_student))

# Exercise 3
quantity_text = "4"
unit_price_text = "12.75"
total_cost = int(quantity_text) * float(unit_price_text)
print("Total cost:", total_cost)  # 51.0

# Exercise 4
print(type(7 / 2))     # <class 'float'>  — "/" always gives a float
print(int(7.9))        # 7                — int() cuts off, it does not round
print(bool("False"))   # True             — any non-empty string is truthy
print("5" + "5")       # 55               — "+" joins strings

# Exercise 5
for answer in (None, "Yes"):
    if answer is None:
        print("No answer")
    else:
        print("Answer:", answer)
