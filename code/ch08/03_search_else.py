customers = ["Asha", "Ravi", "Neha", "Kiran"]
target = input("Kaun sa naam dhoondhein?: ")

for name in customers:
    if name == target:
        print("Mil gaya:", name)
        break
else:
    print("List mein nahi mila:", target)
