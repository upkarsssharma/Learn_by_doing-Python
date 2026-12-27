import re

email_pat = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"
phone_pat = r"^(\+91[- ]?)?[6-9]\d{9}$"

emails = ["asha.sharma@example.in", "wrong@email", "hi@a.co"]
phones = ["+91-9876543210", "5123456789", "9123456789"]

for e in emails:
    print(f"Email {e:<22} -> {bool(re.match(email_pat, e))}")
for p in phones:
    print(f"Phone {p:<22} -> {bool(re.match(phone_pat, p))}")
