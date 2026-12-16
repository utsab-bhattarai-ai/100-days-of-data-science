"""Day 6 — Dictionaries.

Run:  python days/day-006-dictionaries/lesson.py
"""

# --- 1. Creating dictionaries ------------------------------------------------
patient = {"id": 17, "age": 42, "smoker": False}    # key: value pairs
empty = {}                                           # empty DICT (an empty set is set())
city = dict(city="Pokhara", pop=518_000)             # keyword form
pairs = dict([("a", 1), ("b", 2)])                   # from (key, value) tuples
print("patient:", patient)
print("type of {}:", type(empty).__name__)
print("dict(city=..., pop=...) ->", city)
print("dict([('a', 1), ('b', 2)]) ->", pairs)
print("len(patient):", len(patient))
location_temps = {(27.7, 85.3): 18.5}                # tuples are valid keys
print("tuple as a key:", location_temps)
try:
    bad = {["a", "list"]: 1}                         # lists can change, so they can't be keys
except TypeError as err:                             # (error handling comes on Day 11)
    print("list as a key -> TypeError:", err)

# --- 2. Reading values ------------------------------------------------------
print("\npatient['age']:", patient["age"])
try:
    patient["weight"]                                # key doesn't exist
except KeyError as err:
    print("patient['weight'] -> KeyError:", err)
print("patient.get('weight'):", patient.get("weight"))
print("patient.get('weight', 70.0):", patient.get("weight", 70.0))
print("'smoker' in patient:", "smoker" in patient)  # checks KEYS
print("False in patient:", False in patient)        # values are not checked

# --- 3. Adding, changing and removing -----------------------------------------
patient["weight"] = 68.5                             # add
patient["age"] = 43                                  # overwrite
print("\nafter add/overwrite:", patient)
patient.update({"bmi": 23.1, "age": 44})             # several at once
print("after update:", patient)
removed = patient.pop("smoker")                      # remove and return
print("popped 'smoker' ->", removed)
patient.setdefault("visits", 0)                      # added, because it's missing
patient.setdefault("age", 99)                        # ignored, because 'age' exists
print("after setdefault:", patient)
del patient["bmi"]
print("after del 'bmi':", patient)

# --- 4. Keys, values and items -------------------------------------------------
prices = {"apple": 120, "banana": 60, "mango": 200}  # rupees per kg
print("\nkeys  :", list(prices.keys()))
print("values:", list(prices.values()))
print("items :", list(prices.items()))
print("total of all prices:", sum(prices.values()))
print("most expensive:", max(prices, key=prices.get))   # compares by value
print("cheapest      :", min(prices, key=prices.get))
first_item = list(prices.items())[0]
fruit, price = first_item                            # unpack a (key, value) tuple
print(f"first item unpacked: {fruit} costs Rs {price}")
print("sorted by key:", sorted(prices))              # keys in alphabetical order

# --- 5. Counting with a dictionary --------------------------------------------
counts = {}
counts["red"] = counts.get("red", 0) + 1             # first red  -> 1
counts["blue"] = counts.get("blue", 0) + 1           # first blue -> 1
counts["red"] = counts.get("red", 0) + 1             # second red -> 2
print("\ncounts:", counts)
# Preview of Day 8: a loop applies the same line to a whole column.
answers = ["yes", "no", "yes", "yes", "maybe"]
tally = {}
for a in answers:
    tally[a] = tally.get(a, 0) + 1
print("tally of answers (loop preview):", tally)

# --- 6. Nested dictionaries -----------------------------------------------------
user = {"name": "Asha", "address": {"city": "Lalitpur", "zip": "44700"}}
print("\nuser['address']['city']:", user["address"]["city"])
user["address"]["zip"] = "44600"                     # change a nested value
print("updated user:", user)

data = {"city": ["Kathmandu", "Pokhara"], "temp": [18.5, 21.0]}  # columns
print("data['temp'][1]:", data["temp"][1])
data["city"].append("Biratnagar")                    # add a new "row"
data["temp"].append(16.0)
print("columns:", list(data.keys()), "| rows:", len(data["city"]))
print("average temp:", round(sum(data["temp"]) / len(data["temp"]), 2))
