"""Day 2 — Solutions. Try exercises.py on your own first!"""
import math

# Exercise 1
items_sold = 37
unit_price = 4.25
stock_cost = 52.80
revenue = items_sold * unit_price
profit = revenue - stock_cost
print("Revenue:", round(revenue, 2), "Profit:", round(profit, 2))  # 157.25 104.45

# Exercise 2
rows = 1003
batch_size = 64
print("Full batches:", rows // batch_size)          # 15
print("Rows left over:", rows % batch_size)         # 43
print("Batches needed:", math.ceil(rows / batch_size))  # 16

# Exercise 3
old_price = 80
new_price = 92
change_pct = (new_price - old_price) / old_price * 100
print(f"Change: {change_pct}%")  # Change: 15.0%

# Exercise 4
score_texts = ["78", "91.5", "66", "84.25"]
total = 0
for text in score_texts:
    total += float(text)
print("Mean score:", round(total / len(score_texts), 1))  # 79.9

# Exercise 5 (challenge)
salaries_raw = ["$45,000", " 52000 ", "$61,250.50", "12k"]
salaries = []
for raw in salaries_raw:
    text = raw.strip().replace("$", "").replace(",", "")
    if text.lower().endswith("k"):
        value = float(text[:-1]) * 1000
    else:
        value = float(text)
    salaries.append(value)
print("Salaries:", salaries)
print("Total:", round(sum(salaries), 2))                   # 170250.5
print("Average:", round(sum(salaries) / len(salaries), 2))  # 42562.62
