def build_note(title: str, **tags: str) -> str:
    pairs = [f"{k}={v}" for k, v in tags.items()]
    return f"{title} | " + ", ".join(pairs)

print(build_note("Order", status="Paid", mode="UPI"))
