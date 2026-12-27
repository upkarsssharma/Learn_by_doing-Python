class Temperature:
    def __init__(self, celsius: float):
        self._c = celsius

    @property
    def fahrenheit(self) -> float:
        return (self._c * 9 / 5) + 32

t = Temperature(25)
print(f"25 C = {t.fahrenheit:.1f} F")
