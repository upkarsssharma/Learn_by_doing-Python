from functools import lru_cache
import time


@lru_cache(maxsize=64)
def slow_square_sum(n: int) -> int:
    return sum(i * i for i in range(n))


t0 = time.perf_counter()
r1 = slow_square_sum(100_000)
t1 = time.perf_counter()
r2 = slow_square_sum(100_000)
t2 = time.perf_counter()
print(f"Cold: {(t1-t0)*1000:.2f} ms | Warm: {(t2-t1)*1000:.4f} ms")
print("Same result?:", r1 == r2)
