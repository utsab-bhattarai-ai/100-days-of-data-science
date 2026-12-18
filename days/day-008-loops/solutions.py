"""Day 8 — Solutions.

Run:  python days/day-008-loops/solutions.py
"""

# Exercise 1
for n in range(1, 6):                  # stop=6 so that 5 is included
    print(f"{n} squared is {n ** 2}")

# Exercise 2
daily_sales = [210.0, 185.5, 240.0, 198.0, 190.0]
total, count = 0, 0
for sale in daily_sales:
    total += sale
    count += 1
average = total / count
print(f"total={total}, average={average:.2f}")   # total=1023.5, average=204.70

# Exercise 3
answers = ["yes", "no", "yes", "maybe", "yes", "no", "yes"]
answer_counts = {}
for answer in answers:
    answer_counts[answer] = answer_counts.get(answer, 0) + 1
print(answer_counts)                   # {'yes': 4, 'no': 2, 'maybe': 1}

# Exercise 4
temps = [18.2, None, 19.5, 21.0, None, 20.4, -999, 25.0]
clean = []
for t in temps:
    if t is None:
        continue                       # skip missing readings
    if t == -999:
        break                          # sensor failed: ignore everything after
    clean.append(t)
print(clean)                           # [18.2, 19.5, 21.0, 20.4]
print("max:", max(clean))              # max: 21.0

# Exercise 5
users, months = 1_000, 0
while users < 10_000:
    users *= 1.15
    months += 1
    print(f"Month {months}: {round(users)} users")
print(f"Reached 10,000 users after {months} months")   # 17 months

# Bonus: leaderboard
players = ["Mira", "Tomas", "Ishaan"]
points = [310, 295, 240]
for rank, (player, pts) in enumerate(zip(players, points), start=1):
    print(f"{rank}. {player} - {pts} pts")
