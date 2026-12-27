# Day 14 — Object-oriented programming basics (classes)

**Phase 1: Python Fundamentals** · Level: beginner

## Why this matters for data science
You already use objects every day: a list is an object, and `values.append(5)` calls one of its *methods*. pandas and scikit-learn work the same way: `df.head()`, `model.fit(X, y)`, `model.coef_`.
Today you learn to write a small class yourself. After that, library code stops looking like magic.

## 1. Class and object
A **class** is a blueprint. An **object** (or *instance*) is one thing built from it.
```python
class Student:
    pass

a = Student()    # one object
b = Student()    # another, independent object
```
Class names use `PascalCase` (`BankAccount`); functions and variables use `snake_case`.

## 2. `__init__` and attributes
`__init__` runs automatically when you create an object. It stores the starting data in **attributes**.
```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

asha = Student("Asha", [80, 90, 70])
asha.name     # 'Asha'
asha.marks    # [80, 90, 70]
```
`self` is the object itself. You write it as the first parameter, and Python fills it in for you: you pass two arguments, not three.

## 3. Methods
A **method** is a function that lives inside a class and works with the object's own data.
```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def add_mark(self, mark):
        self.marks.append(mark)

asha = Student("Asha", [80, 90, 70])
asha.average()       # 80.0
asha.add_mark(100)
asha.average()       # 85.0
```
Attributes have no parentheses (`asha.name`), methods do (`asha.average()`). The same rule explains `df.shape` and `df.head()` in pandas.

## 4. A readable `print` with `__repr__`
By default, printing an object shows something like `<__main__.Student object at 0x7f...>`. Define `__repr__` to change that:
```python
    def __repr__(self):
        return f"Student({self.name!r}, {self.marks})"
```
Now `print(asha)` shows `Student('Asha', [80, 90, 70, 100])`. The `!r` adds the quotes around the text.

Names with two underscores on each side are *special methods*: Python calls them for you. `__len__`, for example, makes `len(obj)` work.

## 5. Class attributes and instance attributes
```python
class Student:
    pass_mark = 40              # class attribute: shared by all students

    def __init__(self, name):
        self.name = name        # instance attribute: one per student
```
Use a class attribute for a constant that all objects share. **Never put a list or dictionary there** if each object needs its own; every object would change the same one. Create it in `__init__` instead.

## 6. Protecting data with checks
Because objects are created through `__init__`, it is a good place to reject bad data (`raise`, Day 11):
```python
class Expense:
    def __init__(self, category, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.category = category
        self.amount = amount
```
A leading underscore, as in `self._cache`, tells other programmers "internal, please don't touch". Python does not enforce it.

## 7. Inheritance
A class can build on another one and change only what is different:
```python
class Model:
    def __init__(self, name):
        self.name = name

    def predict(self, x):
        raise NotImplementedError

class MeanModel(Model):              # MeanModel is a Model
    def __init__(self):
        super().__init__("mean")     # run the parent's __init__

    def fit(self, y):
        self.mean_ = sum(y) / len(y)
        return self

    def predict(self, x):            # replaces the parent's version
        return [self.mean_ for _ in x]
```
This is the pattern behind scikit-learn: every model has `fit` and `predict`, and values learned from the data end in an underscore (`mean_`, `coef_`).

## 8. Shortcut: `@dataclass`
When a class mostly stores data, let Python write `__init__` and `__repr__` for you:
```python
from dataclasses import dataclass

@dataclass
class Expense:
    category: str
    amount: float
    note: str = ""       # default value; fields with defaults go last

Expense("food", 250.0)   # Expense(category='food', amount=250.0, note='')
```
The type hints (`str`, `float`) are documentation. Python does **not** check them.

## 9. When do I need a class?

| Situation | Use |
|-----------|-----|
| One calculation, input → output | a function |
| A simple record | a dictionary or a `@dataclass` |
| Data plus several functions that all work on it | a class |

Most data analysis code is functions. Don't write a class just because you can.

## Common mistakes
- Forgetting `self`: `def average():` gives `TypeError: ... takes 0 positional arguments but 1 was given`.
- Writing `name = name` instead of `self.name = name` in `__init__`: the value is lost.
- Forgetting the parentheses: `asha.average` is the method itself, `asha.average()` is the result.

## Key takeaways
- A class is a blueprint; an object is one instance of it.
- `__init__` sets up the attributes, and `self` is the current object.
- Methods are functions that belong to an object.
- Inheritance reuses a class; `super()` calls the parent's version.
- `@dataclass` saves typing for classes that mostly store data.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.

Exercises 3 and 4 build the pieces for tomorrow's mini project, the CLI expense tracker.
