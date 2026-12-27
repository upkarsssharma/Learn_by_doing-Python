correct_pin = "4321"
tries = 0

while tries < 3:
    pin = input("ATM PIN daliye: ")
    if pin == correct_pin:
        print("PIN sahi hai! Welcome.")
        break
    tries += 1
    print(f"Galat PIN. Bache chances: {3 - tries}")
else:
    print("Card block ho gaya (3 galat tries).")
