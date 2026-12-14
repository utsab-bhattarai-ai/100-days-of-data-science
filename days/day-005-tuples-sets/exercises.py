"""Day 5 — Exercises. Replace every TODO, then run this file.

Run:  python days/day-005-tuples-sets/exercises.py
"""

# Exercise 1: A weather station record is stored as a tuple.
#   Unpack it into station, temp_c and humidity, then print:
#   "KTM-01: 18.5 °C, 64% humidity"
record = ("KTM-01", 18.5, 64)
# TODO

# Exercise 2: Store a "corrected" record.
#   Tuples can't be changed, so build a NEW tuple with the temperature
#   replaced by 19.0 (keep the station and humidity). Print both tuples.
#   Expected: ('KTM-01', 18.5, 64) ('KTM-01', 19.0, 64)
# TODO

# Exercise 3: Survey responses for "favourite tool".
#   Print how many responses there are, how many DISTINCT tools were named,
#   and the distinct tools in alphabetical order.
#   Expected: 9 4 ['excel', 'python', 'r', 'sql']
responses = ["python", "excel", "python", "sql", "r", "python", "sql", "excel", "python"]
# TODO

# Exercise 4: Two lists of user IDs: people who signed up, and people who
#   actually logged in this week.
#   Print (sorted): users who logged in, users who signed up but never
#   logged in, and any IDs that logged in WITHOUT signing up (a data problem).
#   Expected: [101, 103, 104] [102, 105] [999]
signed_up = [101, 102, 103, 104, 105]
logged_in = [103, 101, 999, 104, 103]
# TODO

# Exercise 5 (challenge): Course enrolments for two semesters.
#   1. Print the students enrolled in BOTH semesters (sorted).
#   2. Print the students who took EXACTLY ONE semester (sorted).
#   3. Print the retention rate: share of spring students who came back in
#      autumn, as a percentage with no decimals.
#   4. Unpack the min and max of the combined list of scores into low, high
#      on ONE line and print "score range: 48-97".
#   Expected:
#   ['asha', 'kiran', 'mira'] ['bal', 'deepa', 'nabin', 'sujan']
#   retention: 60%
#   score range: 48-97
spring = {"asha", "bal", "kiran", "mira", "sujan"}
autumn = {"kiran", "asha", "deepa", "mira", "nabin"}
spring_scores = [72, 48, 90, 66]
autumn_scores = [97, 81, 55]
# TODO
