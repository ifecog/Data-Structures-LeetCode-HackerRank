"""Given an integer array nums, find the subarray with the largest sum, and return its sum."""

def maxSubArray(nums):
    if not nums:
        return 0

    best_ending = nums[0]
    max_sum = nums[0]
    
    for i in range(1, len(nums)):
        # 2 choices
        # a. Start new subarray: just nums[i]
        # b. Extend previous best: best_ending + nums[i]
        best_ending = max(nums[i], best_ending + nums[i])
        
        # Update overall max
        max_sum = max(max_sum, best_ending)
    
    return max_sum

# Example usage
nums = [-2,1,-3,4,-1,2,1,-5,4]
print(maxSubArray(nums))