raw_items = ["  aata ", "DAL", "", "  chai"]
clean = [x.strip().title() for x in raw_items if x.strip()]
assert len(clean) == 3, "3 non-empty items hone chahiye"
print("Clean items:", clean)
