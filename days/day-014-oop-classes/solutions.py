"""Day 14 — Solutions.

Run:  python days/day-014-oop-classes/solutions.py
"""

from dataclasses import dataclass


# Exercise 1
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def is_square(self):
        return self.width == self.height


r = Rectangle(5, 3)
print(r.area())                         # 15
print(r.is_square())                    # False
print(Rectangle(4, 4).is_square())      # True


# Exercise 2
class Temperature:
    def __init__(self, celsius):
        if celsius < -273.15:
            raise ValueError("below absolute zero")
        self.celsius = celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    def __repr__(self):
        return f"Temperature({self.celsius})"


t = Temperature(25)
print(t)                                # Temperature(25)
print(t.to_fahrenheit())                # 77.0
try:
    Temperature(-300)
except ValueError as err:
    print("error:", err)                # error: below absolute zero


# Exercise 3
@dataclass
class Expense:
    category: str
    amount: float
    note: str = ""


print(Expense("food", 250.0, "lunch"))
print(Expense("rent", 12000.0))


# Exercise 4
class ExpenseTracker:
    def __init__(self):
        self.expenses = []              # in __init__, so each tracker has its own

    def add(self, category, amount, note=""):
        self.expenses.append(Expense(category, amount, note))

    def total(self):
        return sum(e.amount for e in self.expenses)

    def by_category(self):
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def __len__(self):
        return len(self.expenses)


tracker = ExpenseTracker()
tracker.add("food", 250.0, "lunch")
tracker.add("rent", 12000.0)
tracker.add("food", 180.0)
print(len(tracker))                     # 3
print(tracker.total())                  # 12430.0
print(tracker.by_category())            # {'food': 430.0, 'rent': 12000.0}
print(len(ExpenseTracker()))            # 0


# Exercise 5 (challenge)
class BudgetTracker(ExpenseTracker):
    def __init__(self, budget):
        super().__init__()              # creates self.expenses
        self.budget = budget

    def remaining(self):
        return self.budget - self.total()

    def add(self, category, amount, note=""):
        super().add(category, amount, note)
        if self.remaining() < 0:
            print("warning: over budget by", -self.remaining())


budget = BudgetTracker(1000.0)
budget.add("food", 800.0)
print(budget.remaining())               # 200.0
budget.add("travel", 300.0)             # warning: over budget by 100.0
print(budget.remaining())               # -100.0
