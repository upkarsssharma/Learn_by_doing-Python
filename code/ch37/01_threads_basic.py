import threading
import time

def download_city(city: str, results: list) -> None:
    time.sleep(0.05)  # fake network wait
    results.append(f"{city}: done")

results = []
threads = [
    threading.Thread(target=download_city, args=(c, results))
    for c in ("Gwalior", "Delhi", "Mumbai")
]

t0 = time.perf_counter()
for th in threads:
    th.start()
for th in threads:
    th.join()

elapsed = time.perf_counter() - t0
print("Results:", sorted(results))
print(f"Elapsed: {elapsed:.2f}s (parallel wait!)")
