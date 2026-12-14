"""Day 5 — Tuples & sets.

Run:  python days/day-005-tuples-sets/lesson.py
"""

# --- 1. Creating tuples -------------------------------------------------------
point = (27.7172, 85.3240)          # a (latitude, longitude) record
row = ("Kathmandu", 1400, True)     # city, elevation (m), is_capital
single = (42,)                      # the trailing comma makes it a tuple
not_a_tuple = (42)                  # parentheses alone do nothing: this is an int
print("point:", point, "| row:", row)
print("type of (42,):", type(single).__name__, "| type of (42):", type(not_a_tuple).__name__)
print("tuple([1, 2, 3]) ->", tuple([1, 2, 3]))
print("len(row):", len(row))

# --- 2. Tuples are read-only --------------------------------------------------
print("\nrow[0]  :", row[0])
print("row[-1] :", row[-1])
print("row[:2] :", row[:2])
try:
    row[0] = "X"                    # not allowed: tuples are immutable
except TypeError as err:            # (error handling comes on Day 11)
    print("row[0] = 'X' ->", "TypeError:", err)
print("row.count(1400):", row.count(1400), "| row.index(True):", row.index(True))
new_row = ("Lalitpur",) + row[1:]   # build a NEW tuple instead of changing one
print("new tuple:", new_row, "| original:", row)

# --- 3. Unpacking ------------------------------------------------------------
lat, lon = point
print(f"\nlat = {lat}, lon = {lon}")
city, elevation, capital = row
print(f"{city} is at {elevation} m, capital? {capital}")
a, b = 1, 2
a, b = b, a                         # swap in one line
print("after swap a, b =", a, b)
first, *rest = [10, 20, 30, 40]     # * collects "everything else" into a list
print("first:", first, "| rest:", rest)
prices = [120, 85, 300, 45]
low, high = min(prices), max(prices)
print("price range:", low, "to", high)
q, r = divmod(17, 5)                # divmod returns a tuple (quotient, remainder)
print("divmod(17, 5):", divmod(17, 5), "-> q =", q, ", r =", r)

# --- 4. Creating sets ---------------------------------------------------------
colors = {"red", "blue", "red", "green"}
print("\ncolors (duplicates removed):", sorted(colors))   # sorted() for stable output
print("set([3, 1, 3, 2, 1]):", set([3, 1, 3, 2, 1]))
empty = set()
print("set() is a", type(empty).__name__, "| {} is a", type({}).__name__)
print("len(colors):", len(colors))

# --- 5. Changing sets and checking membership --------------------------------
tags = {"python", "data"}
tags.add("stats")
tags.add("data")                    # duplicate: nothing happens
tags.update(["ml", "ai"])
print("\ntags after add/update:", sorted(tags))
tags.discard("ai")
tags.discard("not-there")           # no error
tags.remove("ml")
print("tags after discard/remove:", sorted(tags))
print("'data' in tags:", "data" in tags)

survey_answers = ["yes", "no", "yes", "maybe", "no", "yes"]
print("distinct answers:", len(set(survey_answers)), sorted(set(survey_answers)))

# --- 6. Set operations: comparing groups -------------------------------------
jan = {"ana", "bikash", "chen", "dipa"}   # customers who bought in January
feb = {"chen", "dipa", "emil"}            # customers who bought in February
print("\nunion        jan | feb :", sorted(jan | feb))
print("intersection jan & feb :", sorted(jan & feb), "<- retained")
print("difference   jan - feb :", sorted(jan - feb), "<- churned")
print("difference   feb - jan :", sorted(feb - jan), "<- new")
print("symmetric    jan ^ feb :", sorted(jan ^ feb))
print("{'chen'} <= jan        :", {"chen"} <= jan)
retention = len(jan & feb) / len(jan)
print(f"retention rate: {retention:.0%}")
