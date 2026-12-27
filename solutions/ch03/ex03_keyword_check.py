import keyword

words = ["class", "salary", "for", "total", "None"]
for w in words:
    print(w, "-> keyword?", keyword.iskeyword(w))
