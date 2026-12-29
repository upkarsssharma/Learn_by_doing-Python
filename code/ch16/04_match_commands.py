def handle(command: str) -> str:
    match command.split():
        case ["add", item, qty]:
            return f"Added {qty} x {item}"
        case ["remove", item]:
            return f"Removed {item}"
        case ["total"]:
            return "Total: Rs 350"
        case ["help" | "?"]:
            return "Commands: add, remove, total"
        case _:
            return f"Unknown command: {command!r}"


if __name__ == "__main__":
    for cmd in ["add chai 2", "remove samosa", "total", "?", "fly"]:
        print(handle(cmd))
