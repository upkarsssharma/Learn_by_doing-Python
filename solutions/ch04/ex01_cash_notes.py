amount = int(input("Amount (Rs): "))
notes_500 = amount // 500
rem = amount % 500
notes_100 = rem // 100
rem = rem % 100
print("500 ke notes:", notes_500)
print("100 ke notes:", notes_100)
print("Baaki bacha :", rem)
