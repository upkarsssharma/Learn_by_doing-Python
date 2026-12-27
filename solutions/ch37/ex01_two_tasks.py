import threading

out = []
def job(name: str):
    out.append(f"Task {name} ok")

t1 = threading.Thread(target=job, args=("A",))
t2 = threading.Thread(target=job, args=("B",))
t1.start()
t2.start()
t1.join()
t2.join()
print(sorted(out))
