def calc_discount(price: float, pct: float) -> float:
    if price < 0:
        raise ValueError("Price negative nahi ho sakta")
    if not 0 <= pct <= 100:
        raise ValueError("Discount 0-100 ke beech ho")
    return round(price - (price * pct / 100), 2)

def is_valid_pin(pin: str) -> bool:
    return len(pin) == 6 and pin.isdigit() and pin[0] != "0"
