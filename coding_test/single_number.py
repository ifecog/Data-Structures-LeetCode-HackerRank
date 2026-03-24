"""Given a non-empty array of integers nums, every element appears twice except for one. Find that single one. You must implement a solution with a linear runtime complexity and use only constant extra space."""

from collections import Counter

def singleNumber1(nums):
    counter = Counter(nums)
    for num, count in counter.items():
        if count == 1:
            return num
    return -1

def singleNumber(nums):
    result = 0
    for num in nums:
        result ^= num
    return result

nums = [2, 2, 5, 4, 4]
print(singleNumber(nums))