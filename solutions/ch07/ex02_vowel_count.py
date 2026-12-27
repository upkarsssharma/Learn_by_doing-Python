text = input("Sentence likhiye: ").lower()
count = 0
i = 0
while i < len(text):
    if text[i] in "aeiou":
        count += 1
    i += 1
print("Total vowels:", count)
