year = int(input("Saal daliye: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "Leap year hai")
else:
    print(year, "Normal year hai")
