book = {"Asha": "98111", "Ravi": "98222"}
name = input("Naam: ").strip()
print("Number:", book.get(name, "Not found"))
