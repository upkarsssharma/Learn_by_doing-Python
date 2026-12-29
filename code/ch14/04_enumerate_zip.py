items = ["Chai", "Samosa", "Poha"]
prices = [15, 20, 25]

for i, item in enumerate(items, start=1):
    print(i, item)

for item, price in zip(items, prices):
    print(f"{item:<7} Rs {price}")

menu = dict(zip(items, prices))
print("menu:", menu)
