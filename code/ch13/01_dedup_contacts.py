phones = ["98111", "98222", "98111", "98333", "98222"]
unique_phones = set(phones)
print("Total entries :", len(phones))
print("Unique numbers:", len(unique_phones))
print("Sorted list   :", sorted(unique_phones))

unique_phones.add("98444")
unique_phones.discard("00000")  # missing par error nahi
print("After update  :", sorted(unique_phones))
