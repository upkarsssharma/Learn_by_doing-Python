# Solution 2: Rent aur kharche ke baad bachat
name = input("Naam: ")
salary = int(input("Monthly salary (Rs): "))
rent = int(input("Ghar ka rent (Rs): "))
other = int(input("Baaki kharcha (Rs): "))

monthly_save = salary - (rent + other)
yearly_save = monthly_save * 12

print()
print(f"{name}, monthly bachat: Rs {monthly_save:,}")
print(f"Saal bhar ki bachat: Rs {yearly_save:,}")
