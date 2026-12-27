raw_amount = "1250"
raw_tag = "SALE"

amount = int(raw_amount)
letters_list = list(raw_tag)
letters_tuple = tuple(raw_tag)
unique_letters = set(raw_tag)

print("Amount + GST :", amount * 1.18)
print("List         :", letters_list)
print("Tuple        :", letters_tuple)
print("Set size     :", len(unique_letters))
