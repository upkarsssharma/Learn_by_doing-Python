import re

pincode = input("6-digit PIN code: ").strip()
ok = bool(re.match(r"^[1-9]\d{5}$", pincode))
print("Valid Indian PIN?:", ok)
