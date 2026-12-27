from functools import wraps
import time

def timer(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        ms = (time.perf_counter() - start) * 1000
        print(f"[timer] {fn.__name__} took {ms:.2f} ms")
        return result
    return wrapper

@timer
def sum_range(n: int) -> int:
    return sum(range(n))

print("Sum:", sum_range(50_000))
