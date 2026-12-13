"""Day 4 — Solutions.

Run:  python days/day-004-lists-list-operations/solutions.py
"""

# Exercise 1
steps = [6200, 8450, 4300, 10120, 7600, 9900, 3050]
print("First day:", steps[0])               # 6200
print("Last day :", steps[-1])              # 3050
print("Middle 3 :", steps[2:5])             # [4300, 10120, 7600]

# Exercise 2
shopping = ["milk", "sugar", "tea"]
shopping.append("rice")
shopping.extend(["lentils", "ghee"])
shopping.remove("sugar")
print(shopping, len(shopping))              # ['milk', 'tea', 'rice', 'lentils', 'ghee'] 5

# Exercise 3
scores = [75, 88, 62, 75, 91, 54, 80]
total = sum(scores)
print("Total:", total)                      # 525
print("Highest:", max(scores))              # 91
print("Lowest:", min(scores))               # 54
print(f"Mean: {total / len(scores):.2f}")   # 75.00
print("Scored 75:", scores.count(75))       # 2

# Exercise 4
parts = "120.5,254.7,98.2,312.4,298.0".split(",")
rain = [float(parts[0]), float(parts[1]), float(parts[2]),
        float(parts[3]), float(parts[4])]
print(sorted(rain, reverse=True)[:3])       # [312.4, 298.0, 254.7]

# Exercise 5 (challenge)
readings = [22.1, 23.8, -999.0, 21.4, 24.6, 22.7, 23.2]
cleaned = readings.copy()
cleaned.remove(-999.0)
cleaned.sort()                              # [21.4, 22.1, 22.7, 23.2, 23.8, 24.6]
mid = len(cleaned) // 2                     # 3
median = (cleaned[mid - 1] + cleaned[mid]) / 2
print(f"raw: {len(readings)} values | clean: {len(cleaned)} values | median: {median:.2f}")
print("Original still intact:", readings)
