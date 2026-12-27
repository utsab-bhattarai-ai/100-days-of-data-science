"""Day 14 — Object-oriented programming basics (classes).

Run:  python days/day-014-oop-classes/lesson.py
"""

from dataclasses import dataclass


# --- 1. to 5. A class with attributes and methods -------------------------------
class Student:
    """A student with a list of marks."""

    pass_mark = 40                         # class attribute, shared by all

    def __init__(self, name, marks):
        self.name = name                   # instance attributes, one per object
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def add_mark(self, mark):
        self.marks.append(mark)

    def has_passed(self):
        return self.average() >= self.pass_mark

    def __repr__(self):                    # used by print()
        return f"Student({self.name!r}, {self.marks})"

    def __len__(self):                     # used by len()
        return len(self.marks)


asha = Student("Asha", [80, 90, 70])
bikash = Student("Bikash", [35, 30])       # a separate object with its own data

print("attribute :", asha.name)
print("method    :", asha.average())
asha.add_mark(100)
print("after 100 :", asha.average())
print("print()   :", asha)
print("len()     :", len(asha))

# Python turns asha.average() into Student.average(asha): that is what self is
print("same thing:", Student.average(asha))

print()
for student in [asha, bikash]:
    print(f"{student.name:<7} passed? {student.has_passed()}")


# --- 5b. The shared list trap ---------------------------------------------------
class BadBasket:
    items = []                             # one list for ALL baskets


class GoodBasket:
    def __init__(self):
        self.items = []                    # a new list for each basket


print()
for basket_class in [BadBasket, GoodBasket]:
    first, second = basket_class(), basket_class()
    first.items.append("apple")
    print(f"{basket_class.__name__:<10} second basket contains:", second.items)


# --- 6. Protecting data with checks ---------------------------------------------
class CheckedExpense:
    def __init__(self, category, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.category = category
        self.amount = amount


print()
try:
    CheckedExpense("food", -50)
except ValueError as err:
    print("ValueError:", err)


# --- 7. Inheritance -------------------------------------------------------------
class Model:
    """Parent class: what every model has in common."""

    def __init__(self, name):
        self.name = name

    def predict(self, x):
        raise NotImplementedError("each model writes its own predict()")

    def mean_absolute_error(self, x, y):
        errors = [abs(p - actual) for p, actual in zip(self.predict(x), y)]
        return sum(errors) / len(errors)


class MeanModel(Model):
    """Always predicts the mean of the training data."""

    def __init__(self):
        super().__init__("mean")

    def fit(self, x, y):
        self.mean_ = sum(y) / len(y)
        return self

    def predict(self, x):
        return [self.mean_ for _ in x]


class LineModel(Model):
    """Fits a straight line y = intercept + slope * x (least squares)."""

    def __init__(self):
        super().__init__("line")

    def fit(self, x, y):
        mean_x, mean_y = sum(x) / len(x), sum(y) / len(y)
        top = sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y))
        bottom = sum((a - mean_x) ** 2 for a in x)
        self.slope_ = top / bottom
        self.intercept_ = mean_y - self.slope_ * mean_x
        return self

    def predict(self, x):
        return [self.intercept_ + self.slope_ * value for value in x]


hours = [1, 2, 3, 4, 5]                    # hours studied
marks = [52, 58, 61, 70, 74]

print()
for model in [MeanModel(), LineModel()]:
    model.fit(hours, marks)                # both have fit() and predict()
    error = model.mean_absolute_error(hours, marks)
    prediction = model.predict([6])[0]
    print(f"{model.name}: error {error:.2f}, 6 hours -> {prediction:.1f} marks")

print("LineModel is a Model?", isinstance(LineModel(), Model))


# --- 8. Dataclasses -------------------------------------------------------------
@dataclass
class Expense:
    category: str
    amount: float
    note: str = ""


lunch = Expense("food", 250.0)
print()
print(lunch)
print("equal?", lunch == Expense("food", 250.0))   # compares the values
