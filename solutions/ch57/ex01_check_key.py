import hmac


def verify_key(provided: str, expected: str) -> bool:
    return hmac.compare_digest(provided, expected)


if __name__ == "__main__":
    print(verify_key("abc", "abc"), verify_key("abc", "xyz"))
