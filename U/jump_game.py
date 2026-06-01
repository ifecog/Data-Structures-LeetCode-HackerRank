"""You are given an integer array nums. You are initially positioned at the array's first index, and each element in the array represents your maximum jump length at that position.

Return true if you can reach the last index, or false otherwise."""

def canJump(nums):
    farthest = 0
    
    for i in range(len(nums)):
        if i > farthest:
            return False
        
        farthest = max(farthest, i + nums[i])
    
    return True


# Example usage
nums = [2, 3, 1, 1, 4]
print(canJump(nums)) 
