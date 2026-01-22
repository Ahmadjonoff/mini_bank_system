import time
import functools

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"⏱[{func.__name__}] bajarildi: {time.time() - start:.4f} sek")
        return result
    return wrapper

