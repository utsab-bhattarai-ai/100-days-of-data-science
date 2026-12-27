"""Day 14 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-014-oop-classes/exercises.py

The lines that use your class are commented out, because the class does not
exist yet. Remove the "# " in front of them once you have written it.
"""

# Exercise 1: Write a class `Rectangle` with the attributes `width` and
#   `height`, and the methods `area()` and `is_square()`.
#   Expected:
#   15
#   False
#   True
# TODO

# r = Rectangle(5, 3)
# print(r.area())
# print(r.is_square())
# print(Rectangle(4, 4).is_square())

# Exercise 2: Write a class `Temperature` that stores `celsius`. Add a method
#   `to_fahrenheit()` (celsius * 9 / 5 + 32) and a `__repr__` so that print()
#   shows the text below. Raise a ValueError with the message
#   "below absolute zero" if celsius is less than -273.15.
#   Expected:
#   Temperature(25)
#   77.0
#   error: below absolute zero
# TODO

# t = Temperature(25)
# print(t)
# print(t.to_fahrenheit())
# try:
#     Temperature(-300)
# except ValueError as err:
#     print("error:", err)

# Exercise 3: Write a dataclass `Expense` with the fields `category` (str),
#   `amount` (float) and `note` (str, empty by default).
#   Expected:
#   Expense(category='food', amount=250.0, note='lunch')
#   Expense(category='rent', amount=12000.0, note='')
# TODO

# print(Expense("food", 250.0, "lunch"))
# print(Expense("rent", 12000.0))

# Exercise 4: Write a class `ExpenseTracker`. Each tracker has its own list
#   `expenses`, which starts empty. Add these methods:
#   a) add(category, amount, note="") creates an Expense and stores it,
#   b) total() returns the sum of all amounts,
#   c) by_category() returns a dictionary {category: sum of amounts}.
#   Also make len(tracker) return the number of expenses.
#   Expected:
#   3
#   12430.0
#   {'food': 430.0, 'rent': 12000.0}
#   0
# TODO

# tracker = ExpenseTracker()
# tracker.add("food", 250.0, "lunch")
# tracker.add("rent", 12000.0)
# tracker.add("food", 180.0)
# print(len(tracker))
# print(tracker.total())
# print(tracker.by_category())
# print(len(ExpenseTracker()))     # a new tracker must be empty

# Exercise 5 (challenge): Write a class `BudgetTracker` that inherits from
#   `ExpenseTracker`. It takes a `budget`. Add a method `remaining()`, and
#   change add() so that it still stores the expense but also prints
#   "warning: over budget by <amount>" when the total is above the budget.
#   Hint: super().__init__() and super().add(...) reuse the parent's code.
#   Expected:
#   200.0
#   warning: over budget by 100.0
#   -100.0
# TODO

# budget = BudgetTracker(1000.0)
# budget.add("food", 800.0)
# print(budget.remaining())
# budget.add("travel", 300.0)
# print(budget.remaining())
