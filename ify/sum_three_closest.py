"""Given an integer array nums of length n and an integer target, find three integers in nums such that the sum is closest to target.

Return the sum of the three integers.

You may assume that each input would have exactly one solution."""

def threeSumClosest(nums, target):
    nums.sort()
    n = len(nums)
    closest_sum = float('inf')
    
    for i in range(n - 2):
        left, right = i + 1, n - 1
        
        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]
            
            # Update closest sum if the current one is closer to the target
            if abs(current_sum - target) < abs(closest_sum - target):
                closest_sum = current_sum
                
            # Move pointers based on comparison with target
            if current_sum < target:
                left += 1
            elif current_sum > target:
                right -= 1
            else:
                # Exact match found
                return current_sum
            
    return closest_sum

nums = [-1, 2, 1, -4]
target = 1
print(threeSumClosest(nums, target))  # Output: 2
# Explanation: The sum that is closest to 1 is (-1 + 2 + 1 = 2)
