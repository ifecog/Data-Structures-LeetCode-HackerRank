"""Given a list of integers, find the maximum sum of a contiguous subarray such that the first and last elements of the subarray are equal.

A subarray must be non-empty and contiguous.

A subarray of length 1 is also valid, because its first and last elements are the same element."""

def max_subarray_same_ends(nums):
    min_prefix = {} # num -> smallest prefix sum seen before it
    running_sum = 0
    best = max(nums)
    
    for num in nums:
        # If we've seen this value before 
        if num in min_prefix:
            best = max(best, running_sum + num - min_prefix[num])
        
        # Update min prefix before adding num
        if num not in min_prefix:
            min_prefix[num] = running_sum
        else:
            min_prefix[num] = min(min_prefix[num], running_sum)
        
        running_sum += num
    
    return best

nums = [1, 2, 3, 1, 2]
print(max_subarray_same_ends(nums))