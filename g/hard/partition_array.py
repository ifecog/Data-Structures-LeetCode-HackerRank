"""You are given an integer array nums of 2 * n integers. You need to partition nums into two arrays of length n to minimize the absolute difference of the sums of the arrays. To partition nums, put each element of nums into one of the two arrays.

Return the minimum possible absolute difference.
"""

from collections import defaultdict
import bisect

def minimumDifference(nums):
    n = len(nums) // 2
    total = sum(nums)
    
    left = nums[:n]
    right = nums[n:]
    
    left_sums = defaultdict(list)
    right_sums = defaultdict(list)
    
    # DFS function to geneerate subsets
    def dfs(arr, idx, count, curr_sum, store):
        if idx == len(arr):
            store[count].append(curr_sum)
            return
        
        # Dont pick curr element
        dfs(arr, idx + 1, count, curr_sum, count)
        
        # Pick curr element
        dfs(arr, idx + 1, count + 1, curr_sum + arr[idx], store)
        
    dfs(left, 0, 0, 0, left_sums)
    dfs(right, 0, 0, 0, right_sums)
    
    
nums = [3,9,7,3]
print(minimumDifference(nums))


"""Given an integer array nums of 2n integers, group these integers into n pairs (a1, b1), (a2, b2), ..., (an, bn) such that the sum of min(ai, bi) for all i is maximized. Return the maximized sum."""
def arrayPairSum(nums):
    return sum(sorted(nums[::2]))