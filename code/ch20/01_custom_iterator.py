class CountUp:
    def __init__(self, limit: int):
        self.limit = limit
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self) -> int:
        if self.current > self.limit:
            raise StopIteration
        val = self.current
        self.current += 1
        return val

it = iter(CountUp(3))
print(next(it), next(it), next(it))
