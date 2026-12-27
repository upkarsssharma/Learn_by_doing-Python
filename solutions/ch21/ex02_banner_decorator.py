from functools import wraps

def banner(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print("--- START ---")
        out = fn(*args, **kwargs)
        print("---- END ----")
        return out
    return wrapper

@banner
def say_hi():
    print("Namaste!")

say_hi()
