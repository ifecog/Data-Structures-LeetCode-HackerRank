"""Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space."""

def singleNumber(nums):
    res = 0
    for num in nums:
       res ^= num
    return res

nums = [4,1,2,1,2] 
print(singleNumber(nums))

def singleNumber(nums):
    ones = 0
    twos = 0
    
    for num in nums:
        ones = (ones ^ num) & ~twos
        twos = (twos ^ num) & ~ones
    
    return ones