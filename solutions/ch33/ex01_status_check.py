def explain_status(code: int) -> str:
    if code == 200:
        return "OK (success)"
    if code == 404:
        return "Not Found"
    if code >= 500:
        return "Server Error"
    return f"Status {code}"

print(explain_status(200), "|", explain_status(404))
