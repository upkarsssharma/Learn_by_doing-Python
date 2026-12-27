raw_name = "   asha   SHARMA  "
raw_sms = "Rs.1,250.00 debited from A/C XX4521"

clean_name = " ".join(raw_name.strip().split()).title()
parts = raw_sms.split()
amount = parts[0].replace("Rs.", "")

print("Clean Name:", clean_name)
print("Amount    :", amount)
print("Last 4    :", raw_sms[-6:])
print("Reversed  :", "CHAI"[::-1])
