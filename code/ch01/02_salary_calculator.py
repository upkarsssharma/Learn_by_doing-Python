name = input("Aapka naam: ")
salary = int(input("Monthly salary (Rs): "))
kharcha = int(input("Monthly kharcha (Rs): "))

bachat = salary - kharcha
saal_bachat = bachat * 12

print("Namaste " + name + "!")
print("Is mahine ki bachat (Rs):", bachat)
print("Poore saal ki bachat (Rs):", saal_bachat)
