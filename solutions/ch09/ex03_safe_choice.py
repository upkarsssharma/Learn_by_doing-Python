for attempt in range(3):
    ch = input("Option (1-4): ").strip()
    if ch in ("1", "2", "3", "4"):
        print("Valid choice:", ch)
        break
    print("Galat choice, phir try kijiye.")
else:
    print("3 galat tries - exit kar rahe hain.")
