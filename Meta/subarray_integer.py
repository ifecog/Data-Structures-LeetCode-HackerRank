"""Given an array of integers and a target integer, determine if it has a subarray of integerrs that add up to exactly the target"""

def hasSubarrayWithSum(nums, target):
    left = 0
    curr = 0
    
    for right in range(len(nums)):
        curr += nums[right]
        
        # Shrink th window while the sum is too large
        while curr > target and left <= right:
            curr -= nums[left]
            left += 1
        
        if curr == target:
            return True
    
    return False

print(hasSubarrayWithSum([1, 3, 2, 5, 7], 10))  # True → [3,2,5]
print(hasSubarrayWithSum([1, 2, 3], 7))        # False
print(hasSubarrayWithSum([0, 0, 5], 5))        # True


def hasSubarrayWithSum2(nums, target):
    seen = set()
    seen.add(0)
    curr_sum = 0 # to handle subarrays starting at index 0
    
    for num in nums:
        curr_sum += nums # prefix sum
        
        if (curr_sum - target) in seen:
            return True
        
        seen.add(curr_sum)
    
    return False