"""Given an integer array nums and an integer k, return the maximum length of a subarray that sums to k. If there is not one, return 0 instead."""

def maxSubArrayLen(nums, k):
    prefix_index = {0: -1} # prefix_sum -> earliest index
    prefix_sum = 0
    max_len = 0
    
    for i, num in enumerate(nums):
        prefix_sum += num
        
        if (prefix_sum - k) in prefix_index:
            max_len = max(max_len, prefix_index[(prefix_sum - k)])
        
        if prefix_sum not in prefix_index:
            prefix_index[prefix_sum] = i
    
    return max_len


nums = [1, -1, 5, -2, 3]
k = 3
print(maxSubArrayLen(nums, k))  # 4
