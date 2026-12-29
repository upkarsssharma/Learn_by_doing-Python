import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def fetch_city(city: str) -> str:
    time.sleep(0.2)  # fake API wait
    return f"{city}: 24C"


if __name__ == "__main__":
    cities = ["Gwalior", "Delhi", "Mumbai", "Pune", "Jaipur"]
    t0 = time.perf_counter()
    with ThreadPoolExecutor(max_workers=5) as pool:
        futures = {pool.submit(fetch_city, c): c for c in cities}
        results = sorted(f.result() for f in as_completed(futures))
    print(results)
    print(f"5 cities in {time.perf_counter() - t0:.1f}s (not 1.0s)")
