"""Given a binary array, find the maximum number of consecutive 1s in this array if you can flip at most one 0."""

def findMaxConsecutiveOnes(nums):
    left = 0
    zeros = 0
    max_len = 0
    
    for right in range(len(nums)):
        if nums[right] == 0:
            zeros += 1
        
        while zeros > 1:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        
        max_len = max(max_len, right - left + 1)
    
    return max_len