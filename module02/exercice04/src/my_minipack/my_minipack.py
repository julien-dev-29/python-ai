import time
import os
from functools import wraps

def progress(lst: list):
    total = len(lst)
    start = time.time()
    bar = list("                     ")
    for i, elem in enumerate(lst):
        elapsed = time.time() - start
        eta = elapsed / (i + 1) * (total - i - 1)
        purcentage = (elem * 100) / total
        bar[int(purcentage * 2 / 10)] = "="
        bar[int(purcentage * 2 / 10) + 1] = ">"
        print(f"\rETA: {eta:.2f}s [ {purcentage:.0f}%] [{"".join(bar)}] {elem} / {total} | elapsed time {elapsed:.2f}s", end="", flush=True)
        yield elem



def log(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        finish_time = time.perf_counter()
        user = os.environ.get("USER")
        exec_time = (finish_time - start_time)
        func_names = func.__name__.split("_")
        capitalized_names = [name.capitalize() for name in func_names]
        func_name = " ".join(capitalized_names)
        with open("machine.log", "a") as f:
            f.write(f"({user})Running: {func_name:<15} [ exec-time = {exec_time:.5f} ms ]\n")
        return result
    
    return inner