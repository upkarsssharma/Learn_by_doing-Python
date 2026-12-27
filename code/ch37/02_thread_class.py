import threading
import time

class WorkerThread(threading.Thread):
    def __init__(self, label: str, out: list):
        super().__init__()
        self.label = label
        self.out = out

    def run(self) -> None:
        time.sleep(0.03)
        self.out.append(f"{self.label} finished")

out = []
w1 = WorkerThread("API-1", out)
w2 = WorkerThread("API-2", out)
w1.start()
w2.start()
w1.join()
w2.join()
print("Done:", sorted(out))
