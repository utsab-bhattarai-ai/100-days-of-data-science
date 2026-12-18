"""Day 8 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-008-loops/exercises.py
"""

# Exercise 1: Use range() and a for loop to print the squares of 1 to 5,
#   one per line, in the form "3 squared is 9".
#   Expected (first and last lines):
#   1 squared is 1
#   ...
#   5 squared is 25
# TODO

# Exercise 2: Compute the total and the average of `daily_sales` with a loop
#   (accumulator pattern; don't use sum() or len()).
#   Print the average rounded to 2 decimals.
#   Expected: total=1023.5, average=204.70
daily_sales = [210.0, 185.5, 240.0, 198.0, 190.0]
# TODO

# Exercise 3: Count how many survey answers fall into each category and store
#   the counts in a dictionary called `answer_counts`. Print it.
#   Expected: {'yes': 4, 'no': 2, 'maybe': 1}
answers = ["yes", "no", "yes", "maybe", "yes", "no", "yes"]
# TODO

# Exercise 4: Clean a list of temperature readings with a loop:
#   - skip None values (continue)
#   - stop completely at the first reading of -999 (break)
#   - put every other reading into a new list `clean`
#   Then print `clean` and the highest value in it.
#   Expected:
#   [18.2, 19.5, 21.0, 20.4]
#   max: 21.0
temps = [18.2, None, 19.5, 21.0, None, 20.4, -999, 25.0]
# TODO

# Exercise 5 (challenge): A website had 1_000 users and grows 15% per month.
#   Use a while loop to find how many months it takes to reach at least
#   10_000 users. Print each month as "Month 1: 1150 users" (round users
#   to a whole number when printing), then the final answer.
#   Bonus: use zip() + enumerate() to print a ranked leaderboard from
#   `players` and `points` like "1. Mira - 310 pts" (they're already sorted).
#   Expected (last lines of the growth part):
#   Month 17: 10761 users
#   Reached 10,000 users after 17 months
players = ["Mira", "Tomas", "Ishaan"]
points = [310, 295, 240]
# TODO
