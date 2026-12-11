# Day 2 — Numbers, Arithmetic & Type Conversion

**Phase 1: Python Fundamentals** · Level: absolute beginner

## Why this matters for data science
Averages, percentages, growth rates and conversions are the everyday maths of data work.
Yesterday you met `int` and `float`; today you learn to calculate with them and to clean numbers that arrive as messy text.

## 1. Arithmetic operators
| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `+` `-` `*` | add, subtract, multiply | `7 * 3` | `21` |
| `/` | division (always a float) | `7 / 2` | `3.5` |
| `//` | floor division | `7 // 2` | `3` |
| `%` | remainder (modulo) | `7 % 2` | `1` |
| `**` | power | `2 ** 3` | `8` |

```python
total_sales = 1250 + 980 + 1430
average = total_sales / 3          # 1220.0
```
`//` and `%` are handy for splitting things up, e.g. 130 minutes = `130 // 60` hours and `130 % 60` minutes.

## 2. Order of operations
Python follows the usual maths rules: `**` first, then `* / // %`, then `+ -`. Use brackets to be clear.
```python
growth = (new - old) / old * 100   # percent change
```

## 3. Updating variables: `+=`, `-=`, `*=`
```python
count = 0
count += 1     # same as count = count + 1
```

## 4. Built-in number helpers
```python
round(3.14159, 2)   # 3.14
abs(-12)            # 12
min(4, 9, 2)        # 2
max(4, 9, 2)        # 9
sum([4, 9, 2])      # 15
```
For more maths, `import math`: `math.sqrt(16)`, `math.floor(2.7)`, `math.ceil(2.1)`, `math.log(100, 10)`.

## 5. Floats are approximations
```python
0.1 + 0.2              # 0.30000000000000004
round(0.1 + 0.2, 2)    # 0.3
math.isclose(0.1 + 0.2, 0.3)   # True — compare floats this way, not with ==
```

## 6. Type conversion in practice
Numbers in files are text, often with extra characters. Clean first, then convert.
```python
price = float("$1,299.50".replace("$", "").replace(",", ""))   # 1299.5
int("42")         # 42
int(float("3.0")) # 3 — int("3.0") would raise ValueError
int(9.99)         # 9 — int() truncates, it does not round
```
Mixing types: `int + float` gives a `float`; `"5" + 5` is an error — convert first.

## Key takeaways
- `/` always returns a float; `//` and `%` give the whole part and the remainder.
- Use brackets for clarity and `round()` for display.
- Never compare floats with `==`; use `math.isclose()`.
- Strip symbols like `$` and `,` before converting text to numbers.

## Today's practice
Open [exercises.py](exercises.py), replace each `TODO`, and run it. Check with [solutions.py](solutions.py) afterwards.
