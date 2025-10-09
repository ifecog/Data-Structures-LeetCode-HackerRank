"""Given an array of integers nums, find the length of the longest increasing subsequence (LIS). A subsequence is a sequence that can be derived by deleting some or no elements without changing the order of the remaining elements."""

import bisect

def lengthOfLIS(nums):
    sub = []
    
    for num in nums:
        i = bisect.bisect_left(sub, num)
        if i == len(sub):
            sub.append(num)
        else:
            sub[i] = num
    
    return len(sub)


# Example usage
nums = [10,9,2,5,3,7,101,18]
print(lengthOfLIS(nums))