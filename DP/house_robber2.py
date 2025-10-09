"""You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed. All houses at this place are arranged in a circle. That means the first house is the neighbor of the last one. Meanwhile, adjacent houses have a security system connected, and it will automatically contact the police if two adjacent houses were broken into on the same night.

    Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

    Args:
        nums (array): an array of integers
    
    Returns:
        int: maximum amount of money that can be robbed
"""
    
def rob(nums):
    if not nums:
        return 0
    
    n = len(nums)
    if n == 1:
        return nums[0]
    
    def rob_linear(houses):
        if not houses:
            return 0
        
        n = len(houses)
        if n == 1:
            return houses[0]
        
        prev2 = houses[0]
        prev1 = max(houses[0], houses[1])
        
        for i in range(2, n):
            curr = max(prev1, prev2 + houses[i])
            prev2 = prev1
            prev1 = curr
        
        return prev1
    
    # Compute the maximum money in both scenarios (1) Exclude the last house (2) Exclude the first house
    return max(rob_linear(nums[1:]), rob_linear(nums[:-1]))


# Example usage
nums = [2,3,2]
print(rob(nums))