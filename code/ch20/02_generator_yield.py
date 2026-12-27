def stream_bills(count: int):
    """Yield one bill at a time instead of building a big list."""
    for i in range(1, count + 1):
        yield f"BILL-{i:03d}"

gen = stream_bills(4)
print("First:", next(gen))
print("Rest :", list(gen))
