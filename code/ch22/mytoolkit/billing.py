def add_gst(amount: float, rate: float = 5.0) -> float:
    return round(amount * (1 + rate / 100), 2)

def split_amount(total: float, people: int) -> float:
    return round(total / people, 2)
