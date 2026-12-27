bills = [450, 1200, 800, 2500, 300]

# List comprehension: 1000+ bills with 10% discount
big_after_disc = [b * 0.9 for b in bills if b >= 1000]

# Dict comprehension: label each bill
labels = {b: "High" if b >= 1000 else "Low" for b in bills}

# Set comprehension: unique first letters
names = ["Asha", "Amit", "Ravi", "Neha"]
initials = sorted({n[0] for n in names})

print("Big bills:", big_after_disc)
print("Labels   :", labels)
print("Initials :", initials)
