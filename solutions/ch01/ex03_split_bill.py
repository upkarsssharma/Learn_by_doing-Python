# Solution 3: Doston mein bill split karna
bill = float(input("Total bill (Rs): "))
friends = int(input("Kitne dost hain: "))

per_head = bill / friends
print(f"Har ek ka hissa: Rs {per_head:.2f}")
