class MathHelper:
    @staticmethod
    def is_positive(n: float) -> bool:
        return n > 0

print("10 > 0?:", MathHelper.is_positive(10))
