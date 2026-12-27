cart = ["aata", "dal", "chai"]
cart.append("sugar")
cart.insert(1, "oil")
print("Cart:", cart)
print("First two:", cart[:2])
print("Last item:", cart[-1])

cart.remove("oil")
popped = cart.pop()
print("Removed last:", popped)
print("Final cart:", cart)
