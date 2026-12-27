t1 = (10, 20, 30, 20)
t2 = (40, 50)
print("Concat  :", t1 + t2)
print("Repeat  :", t2 * 2)
print("Count 20:", t1.count(20))
print("Index 30:", t1.index(30))

for i, val in enumerate(t1):
    print(f"  pos {i} -> {val}")
