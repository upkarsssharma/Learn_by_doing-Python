amounts = [500, -100, 1200, 0, 800]
total = 0

for amt in amounts:
    if amt <= 0:
        continue  # galat ya zero entry chhod do
    total += amt

print("Valid total: Rs", total)

for item in ["a", "b"]:
    pass  # baad mein logic likhenge
print("pass ne koi error nahi diya.")
