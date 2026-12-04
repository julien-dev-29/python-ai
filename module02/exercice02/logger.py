from functools import wraps

import os
import time
from random import randint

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

class CoffeeMachine:

    water_level = 100

    @log
    def start_machine(self):
        if self.water_level > 20:
            return True
        else:
            print("Please add water!")
            return False
    @log
    def boil_water(self):
        return "boiling..."

    @log
    def make_coffee(self):
        if self.start_machine():
            for _ in range(20):
                time.sleep(0.1)
                self.water_level -= 1
            print(self.boil_water())
            print("Coffee is ready!")

    @log
    def add_water(self, water_level):
        time.sleep(randint(1, 5))
        self.water_level += water_level
        print("Blub blub blub...")
    
if __name__ == "__main__":
    machine = CoffeeMachine()
    for i in range(0, 5):
        machine.make_coffee()

    machine.make_coffee()
    machine.add_water(70)