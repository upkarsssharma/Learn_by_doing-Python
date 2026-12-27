def total_sum(*nums: int) -> int:
    return sum(nums)

def show_profile(**info: str) -> None:
    for key, val in info.items():
        print(f"  {key}: {val}")

print("Sum:", total_sum(10, 20, 30, 40))
show_profile(name="Ravi", role="Analyst", city="Indore")
