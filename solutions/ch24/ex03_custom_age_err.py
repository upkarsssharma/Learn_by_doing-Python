class InvalidAgeError(Exception):
    pass

def check_age(age: int) -> None:
    if age < 0 or age > 120:
        raise InvalidAgeError(f"Galat age: {age}")
    print("Valid age:", age)

try:
    check_age(-5)
except InvalidAgeError as e:
    print("Caught:", e)
