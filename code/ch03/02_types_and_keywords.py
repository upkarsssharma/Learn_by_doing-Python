import keyword

values = [42, 3.14, "Gwalior", True, None]
for v in values:
    print(repr(v), "->", type(v).__name__)

print("Total Python keywords:", len(keyword.kwlist))
print("First 8:", keyword.kwlist[:8])
