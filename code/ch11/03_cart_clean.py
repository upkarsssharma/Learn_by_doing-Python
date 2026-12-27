prices = [420, 150, 90, 260]
prices.sort()
print("Sorted:", prices)
print(f"Min: {prices[0]} | Max: {prices[-1]}")
print(f"Count: {len(prices)} | Total: Rs {sum(prices)}")
for idx, p in enumerate(prices, start=1):
    print(f"  Item {idx}: Rs {p}")
