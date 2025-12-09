def solve(nums):
    return sum(1 if nums[i] == nums[j] else 0 for i in range(len(nums)) for j in range(i + 1, len(nums)))