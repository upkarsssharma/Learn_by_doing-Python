from concurrent.futures import ProcessPoolExecutor
import os


def sum_squares(n: int) -> int:
    return sum(i * i for i in range(n))


def main() -> None:
    tasks = [200_000, 250_000, 300_000]
    cpus = os.cpu_count() or 1
    with ProcessPoolExecutor() as pool:
        results = list(pool.map(sum_squares, tasks))
    print("CPU cores :", cpus)
    print("Results   :", results)


if __name__ == "__main__":
    main()
