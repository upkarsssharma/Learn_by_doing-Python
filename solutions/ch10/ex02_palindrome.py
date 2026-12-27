word = input("Word daliye: ").strip().lower()
if word == word[::-1]:
    print("Palindrome hai!")
else:
    print("Palindrome nahi hai.")
