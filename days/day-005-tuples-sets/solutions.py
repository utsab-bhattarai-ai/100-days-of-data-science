"""Day 5 — Solutions.

Run:  python days/day-005-tuples-sets/solutions.py
"""

# Exercise 1
record = ("KTM-01", 18.5, 64)
station, temp_c, humidity = record
print(f"{station}: {temp_c} °C, {humidity}% humidity")   # KTM-01: 18.5 °C, 64% humidity

# Exercise 2
corrected = record[:1] + (19.0,) + record[2:]   # or (station, 19.0, humidity)
print(record, corrected)                         # ('KTM-01', 18.5, 64) ('KTM-01', 19.0, 64)

# Exercise 3
responses = ["python", "excel", "python", "sql", "r", "python", "sql", "excel", "python"]
tools = set(responses)
print(len(responses), len(tools), sorted(tools))  # 9 4 ['excel', 'python', 'r', 'sql']

# Exercise 4
signed_up = [101, 102, 103, 104, 105]
logged_in = [103, 101, 999, 104, 103]
signed, active = set(signed_up), set(logged_in)
print(sorted(signed & active), sorted(signed - active), sorted(active - signed))
# [101, 103, 104] [102, 105] [999]

# Exercise 5 (challenge)
spring = {"asha", "bal", "kiran", "mira", "sujan"}
autumn = {"kiran", "asha", "deepa", "mira", "nabin"}
spring_scores = [72, 48, 90, 66]
autumn_scores = [97, 81, 55]

both = spring & autumn
one_only = spring ^ autumn
print(sorted(both), sorted(one_only))
retention = len(both) / len(spring)
print(f"retention: {retention:.0%}")                 # retention: 60%
all_scores = spring_scores + autumn_scores
low, high = min(all_scores), max(all_scores)
print(f"score range: {low}-{high}")                  # score range: 48-97
