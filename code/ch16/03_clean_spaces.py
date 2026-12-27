import re

dirty = "Bill   No:  1042\t\tAmount:   Rs  500"
clean = re.sub(r"\s+", " ", dirty).strip()
print("Clean line:", clean)
print("Digits    :", re.findall(r"\d+", clean))
