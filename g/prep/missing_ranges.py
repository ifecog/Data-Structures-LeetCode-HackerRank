"""You are given an inclusive range [lower, upper] and a sorted unique integer array nums, where all elements are within the inclusive range.

A number x is considered missing if x is in the range [lower, upper] and x is not in nums.

Return the shortest sorted list of ranges that exactly covers all the missing numbers. That is, no element of nums is included in any of the ranges, and each missing number is covered by one of the ranges."""

from typing import List

def findMissingRanges(nums: List[int], lower: int, upper: int) -> List[List[int]]:
    res = []
    prev = lower - 1
    
    for num in nums + [upper + 1]:
        if num - prev >= 2:
            res.append([prev + 1, num - 1])
        prev = num
    
    return res    
    
nums = [0,1,3,50,75]
lower = 0
upper = 99
print(findMissingRanges(nums, lower, upper))


def summaryRanges(nums):
    if not nums:
        return []
    
    res = []
    n = len(nums)
    i = 0
    
    while i < n:
        start = nums[i]
        while i < n and nums[i + 1] == nums[i] + 1:
            i += 1
        end = nums[i]
        
        if start == end:
            res.append(f"{start}")
        else:
            res.append(f"{start}->{end}")
        
        i += 1
    
    return res