stock = {"aata": 20, "dal": 15, "chai": 35}

print("Keys  :", list(stock.keys()))
print("Values:", list(stock.values()))
for item, qty in stock.items():
    print(f"  {item:<5} -> {qty} packets")

removed = stock.pop("dal")
print("Popped dal:", removed)
stock.setdefault("oil", 10)
print("Final stock:", stock)
