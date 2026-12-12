"""Day 3 — Solutions.

Run:  python days/day-003-strings-methods-fstrings/solutions.py
"""

# Exercise 1
raw_name = "   rAM bahadur THAPA   "
clean_name = raw_name.strip().title()
print(clean_name)                          # Ram Bahadur Thapa

# Exercise 2
order_id = "KTM-2026-00451"
store = order_id[:3]
year = order_id[4:8]
order_number = order_id[-5:]
print(store, year, order_number)           # KTM 2026 00451
print(int(order_number))                   # 451

# Exercise 3
email = "Sita.K@DataMail.org"
user, domain = email.lower().split("@")
print(f"user: {user} | domain: {domain}")
print("Ends with .org?", domain.endswith(".org"))

# Exercise 4
csv_line = "Notebook,12,127.5"
product, qty_text, price_text = csv_line.split(",")
qty = int(qty_text)
price = float(price_text)
print(f"{product} x {qty} = Rs {qty * price:,.2f}")   # Notebook x 12 = Rs 1,530.00

# Exercise 5 (challenge)
raw_share = "  64.5% "
raw_region = "  gANDAKI "
raw_count = "1,204"

share = float(raw_share.strip().replace("%", "")) / 100   # 0.645
region = raw_region.strip().title()                        # 'Gandaki'
count = int(raw_count.replace(",", ""))                    # 1204

print(f"Region: {region:<9}| Respondents: {count:>6,} | Yes: {share:.1%}")
