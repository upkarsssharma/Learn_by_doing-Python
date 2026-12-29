def gst_total(amount: float, rate: float = 0.18) -> float:
    return round(amount * (1 + rate), 2)


def cheapest(menu: dict[str, int]) -> str | None:
    if not menu:
        return None
    return min(menu, key=menu.get)


def tags(*names: str) -> list[str]:
    return [n.strip().lower() for n in names]


if __name__ == "__main__":
    print(gst_total(500))
    print(cheapest({"chai": 15, "samosa": 20}))
    print(cheapest({}))
    print(tags(" UPI ", "Paid"))
    print(gst_total.__annotations__)
