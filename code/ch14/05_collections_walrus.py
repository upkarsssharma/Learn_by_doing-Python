from collections import Counter, defaultdict, namedtuple

orders = ["chai", "samosa", "chai", "poha", "chai", "samosa"]
count = Counter(orders)
print("Counter    :", count)
print("Top 2      :", count.most_common(2))

by_city = defaultdict(list)
for city, amt in [("Delhi", 120), ("Gwalior", 80), ("Delhi", 60)]:
    by_city[city].append(amt)
print("defaultdict:", dict(by_city))

Bill = namedtuple("Bill", ["bill_no", "total"])
b = Bill(1042, 350)
print("namedtuple :", b.bill_no, b.total)

# Walrus := (assign + check in one line, Python 3.8+)
if (n := len(orders)) > 5:
    print(f"Busy day: {n} orders")
