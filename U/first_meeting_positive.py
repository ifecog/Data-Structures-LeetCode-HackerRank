"""Given an unsorted integer array nums. Return the smallest positive integer that is not present in nums.

You must implement an algorithm that runs in O(n) time and uses O(1) auxiliary space."""

# In a 1-indexed array, nums[nums[i] - 1] = nums[i] and nums[i] = i + 1

def firstMissingPositive(nums):
    n = len(nums)
    
    # Place each number in its correct index
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            # Swap nums[i] to its correct position
            nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]
            
    print(nums)
            
    # Find the first index where nums[i] != i + 1
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
        
    # If all in place, smallest missing is n + 1
    return n + 1
    
    
# Example usage
nums = [3, 4, -1, 1]
print(firstMissingPositive(nums))