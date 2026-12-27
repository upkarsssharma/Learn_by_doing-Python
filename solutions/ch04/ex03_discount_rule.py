bill = float(input("Bill (Rs): "))
member = input("Member (yes/no): ") == "yes"
ok = bill >= 1000 or member
print("Discount milega?:", ok)
