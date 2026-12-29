def describe(resp: dict) -> str:
    match resp:
        case {"status": 200, "data": {"temp": t}}:
            return f"OK, temp {t} C"
        case {"status": 404}:
            return "City not found"
        case {"status": code} if code >= 500:
            return f"Server error {code}, retry later"
        case _:
            return "Unexpected response"


if __name__ == "__main__":
    print(describe({"status": 200, "data": {"temp": 24.5}}))
    print(describe({"status": 404}))
    print(describe({"status": 503}))
