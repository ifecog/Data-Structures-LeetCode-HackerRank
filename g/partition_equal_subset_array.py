"""Given an integer array nums, return true if you can partition the array into two subsets such that the sum of the elements in both subsets is equal or false otherwise."""

def canPartition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2 == 1:
        return False
    
    target = total // 2
    possible = {0}
    
    for num in nums:
        new_sums = set()
        
        for s in possible:
            new_sums.add(s + num)
            
        possible = possible | new_sums
        
        if target in possible:
            return True
    
    return target in possible
    
    
def canPartition2(nums: list[int]) -> bool:
    total = sum(nums)
    
    # If total sum is odd... can't split
    if total % 2 == 1:
        return False
    
    target = total // 2
    
    dp = [False] * (target + 1)
    dp[0] = True
    
    for num in nums:
        # Traverse backwards to avoid reuse
        for s in range(target, num - 1, -1):
            dp[s] = dp[s] or dp[s - num]
    
    return dp[target]


nums = [1,5,11,5]
print(canPartition(nums))