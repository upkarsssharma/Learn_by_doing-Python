from functools import wraps

def retry_once(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except ValueError:
            print("Retrying once...")
            return fn(*args, **kwargs)
    return wrapper

tries = {"n": 0}

@retry_once
def flaky():
    tries["n"] += 1
    if tries["n"] == 1:
        raise ValueError("temporary")
    return "Success on try 2!"

print(flaky())
