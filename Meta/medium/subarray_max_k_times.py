"""You are given an integer array nums and a positive integer k.

Return the number of subarrays where the maximum element of nums appears at least k times in that subarray.

A subarray is a contiguous sequence of elements within an array.
"""

def countSubarrays(nums, k):
    max_val = max(nums)
    n = len(nums)
    ans = 0
    cnt = 0
    left = 0
    
    for right in range(n):
        if nums[right] == max_val:
            cnt += 1
            
        # Once we have at least k occurrences of max_val
        while cnt >= k:
            # All subarrays ending at 'right' or further are valid
            # Specifically, if nums[left...right] is valid, 
            # then nums[left...right], nums[left...right+1], ..., nums[left...n-1] are valid.
            ans += n - right
            
            # Shrink window from the left
            if nums[left] == max_val:
                cnt -= 1
            left += 1
            
    return ans
