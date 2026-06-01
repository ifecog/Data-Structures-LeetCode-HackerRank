"""Given a list of integers, find the maximum sum of a contiguous subarray such that the first and last elements of the subarray are equal.

A subarray must be non-empty and contiguous.

A subarray of length 1 is also valid, because its first and last elements are the same element."""

def max_subarray_same_ends(nums):
    prefix_sums = {} # value -> min prefix seen
    prefix = 0
    res = max(nums)
    
    for num in nums:       
        # If we've seen this value before 
        if num in prefix_sums:
            res = max(res, prefix + num - prefix_sums[num])
        
        # Update min prefix before adding num
        if num not in prefix_sums:
            prefix_sums[num] = prefix
        else:
            prefix_sums[num] = min(prefix_sums[num], prefix)
        
        prefix += num        
    
    return res


nums = [1, 2, 3, 1, 2]
print(max_subarray_same_ends(nums))