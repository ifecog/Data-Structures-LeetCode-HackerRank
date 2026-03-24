"""An integer array is called arithmetic if it consists of at least three elements and if the difference between any two consecutive elements is the same.

For example, [1,3,5,7,9], [7,7,7,7], and [3,-1,-5,-9] are arithmetic sequences.
Given an integer array nums, return the number of arithmetic subarrays of nums.

A subarray is a contiguous subsequence of the array."""


def numberOfArithmeticSlices(nums: list[int]) -> int:
    n = len(nums)
    if n < 3:
        return 0
    
    curr = 0
    total = 0
    
    for i in range(2, n):
        if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
            curr += 1
            total += curr
        else:
            curr = 0
    
    return total


nums = [1,2,3,4]
print(numberOfArithmeticSlices(nums))


# """Given an integer array nums, return the number of all the arithmetic subsequences of nums.

# A sequence of numbers is called arithmetic if it consists of at least three elements and if the difference between any two consecutive elements is the same.

# For example, [1, 3, 5, 7, 9], [7, 7, 7, 7], and [3, -1, -5, -9] are arithmetic sequences.
# For example, [1, 1, 2, 5, 7] is not an arithmetic sequence.
# A subsequence of an array is a sequence that can be formed by removing some elements (possibly none) of the array.

# For example, [2,5,10] is a subsequence of [1,2,1,2,4,1,5,10].
# The test cases are generated so that the answer fits in 32-bit integer."""
# from collections import defaultdict

# def numberOfArithmeticSlices(nums: list[int]) -> int:
#     # dp[i][diff] is the number of arithmetic =subsequences ending at index i with common difference diff at length >= 2
#     n = len(nums)
#     dp = [defaultdict(int) for _ in range(n)]
#     res = 0
    
#     for i in range(n):
#         for j in range(i):
#             diff = nums[i] - nums[j]
            
#             count = dp[j][diff]
#             res += count    # sequences length >= 3
#             dp[i][diff] += dp[j][diff] + 1
    
#     return res

# nums = [2, 4, 6, 8, 10]
# print(numberOfArithmeticSlices(nums))