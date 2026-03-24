"""Given an array of integers nums and an integer m, find the length of the longest contiguous subarray such that the sum of its elements ≤ m.

Example:

nums = [1, 2, 3, 4, 5]
m = 9
# Subarrays with sum ≤ 9: [1,2,3,4] sum=10 (too big), [2,3,4] sum=9
# Output: 3"""

def longestSubarray(nums, m):
    left = 0
    curr_sum = 0
    max_len = 0
    
    for right in range(len(nums)):
        curr_sum += nums[right]
        
        while curr_sum > m and left <= right:
            curr_sum -= nums[left]
            left += 1
        
        max_len = max(max_len, right - left + 1)
    
    return max_len