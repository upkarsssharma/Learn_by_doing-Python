msg = "chai samosa chai biscuit chai samosa"
counts = {}
for word in msg.split():
    counts[word] = counts.get(word, 0) + 1
print("Word counts:", counts)
