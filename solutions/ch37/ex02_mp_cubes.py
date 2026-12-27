from concurrent.futures import ProcessPoolExecutor


def cube(x: int) -> int:
    return x ** 3


def main() -> None:
    nums = [2, 3, 4, 5]
    with ProcessPoolExecutor() as pool:
        print("Cubes:", list(pool.map(cube, nums)))


if __name__ == "__main__":
    main()
