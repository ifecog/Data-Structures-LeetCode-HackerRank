"""Given an array of numbers, partition them into groups of exactly 3 such that

max(group) - min(group) <= d

If it's impossible, return failure."""

def divideIntoTriplets(nums, d):
    nums.sort()
    
    if len(nums) % 3 != 0:
        return []
    
    ans = []
    
    for i in range(0, len(nums), 3):
        group = nums[i:i+3]
        
        if group[2] - group[0] > d:
            return []
        
        ans.append(group)
    
    return ans

nums = [4,2,10,12,11,3]
d = 2
print(divideIntoTriplets(nums, d))