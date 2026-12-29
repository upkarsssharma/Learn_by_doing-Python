import threading
import time

stock = {"rice": 100}
lock = threading.Lock()


def sell_unsafe(n):
    for _ in range(n):
        current = stock["rice"]
        time.sleep(0)  # let another thread jump in
        stock["rice"] = current - 1


def sell_safe(n):
    for _ in range(n):
        with lock:  # only 1 thread at a time
            current = stock["rice"]
            time.sleep(0)
            stock["rice"] = current - 1


if __name__ == "__main__":
    for fn in (sell_unsafe, sell_safe):
        stock["rice"] = 100
        ts = [
            threading.Thread(target=fn, args=(25,))
            for _ in range(4)
        ]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        left = stock["rice"]
        print(f"{fn.__name__:<11} -> left: {left} (expected 0)")
