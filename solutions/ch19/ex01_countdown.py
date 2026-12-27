def countdown(n: int) -> None:
    if n <= 0:
        print("Start!")
        return
    print(n)
    countdown(n - 1)

countdown(3)
