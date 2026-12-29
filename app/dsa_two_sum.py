def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for idx, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], idx]
        seen[num] = idx
    raise ValueError("No two sum solutions found")
