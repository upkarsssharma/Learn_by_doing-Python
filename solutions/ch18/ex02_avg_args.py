def average(*nums: float) -> float:
    if not nums:
        return 0.0
    return sum(nums) / len(nums)

print("Avg:", average(10, 20, 30, 40))
