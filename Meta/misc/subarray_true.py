"""Given an array of integers nums and an integer k, determine if it has a subarray of integers that add up to exactly the target"""

def hasSubarraySum(nums, k):
    # Hash set to store prefix sums we've seen so far
    seen_prefix_sums = {0}  # Initialize with 0 (empty subarray sum)
    curr_sum = 0  # Running sum of elements
    
    for num in nums:
        curr_sum += num
        
        # Check if there exists a prefix sum such that:
        # curr_sum - prefix_sum = k
        # Which means: prefix_sum = curr_sum - k
        if (curr_sum - k) in seen_prefix_sums:
            return True
        
        # Add current prefix sum to the set
        seen_prefix_sums.add(curr_sum)
    
    return False

nums = [1,1,1]
k = 2
print(hasSubarraySum(nums, k))