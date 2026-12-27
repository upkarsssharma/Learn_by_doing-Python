name = input("Aapka naam: ")
salary = int(input("Monthly salary (Rs): "))
kharcha = int(input("Monthly kharcha (Rs): "))

bachat = salary - kharcha
saal_bachat = bachat * 12

print()
print("------ Salary Summary ------")
print(f"Naam           : {name}")
print(f"Monthly Salary : Rs {salary:,}")
print(f"Monthly Kharcha: Rs {kharcha:,}")
print(f"Monthly Bachat : Rs {bachat:,}")
print(f"Yearly Bachat  : Rs {saal_bachat:,}")
print("----------------------------")
