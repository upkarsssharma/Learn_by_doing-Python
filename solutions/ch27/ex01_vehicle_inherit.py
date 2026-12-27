class Vehicle:
    def start(self) -> str:
        return "Engine started"

class Bike(Vehicle):
    def wheels(self) -> int:
        return 2

b = Bike()
print(b.start(), "| wheels:", b.wheels())
