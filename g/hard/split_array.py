"""Given an integer array nums and an integer k, split nums into k non-empty subarrays such that the largest sum of any subarray is minimized.

Return the minimized largest sum of the split.

A subarray is a contiguous part of the array."""

def splitArray(nums, k):
    left, right = max(nums), sum(nums)
    
    # Function to check if we can split nums into <= k subarrays
    # such that no subarray has sum > max_sum
    def can_split(max_sum) -> bool:
        subarrays = 1
        curr_sum = 0
        
        for num in nums:
            # If adding num stays within the allowed max_sum, keep expanding
            if curr_sum + num <= max_sum:
                curr_sum += num
            else:
                # Otherwise, we mnust start a new subarray
                subarrays += 1
                curr_sum = num                
        
        return subarrays <= k
    
    while left < right:
        mid = (left + right) // 2
        if can_split(mid):
            right = mid
        else:
            left = mid + 1
    
    return left


nums = [7,2,5,10,8]
k = 2
print(splitArray(nums, k))