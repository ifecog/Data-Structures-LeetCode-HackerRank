"""You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed. All houses at this place are arranged in a circle. That means the first house is the neighbor of the last one. Meanwhile, adjacent houses have a security system connected, and it will automatically contact the police if two adjacent houses were broken into on the same night.

    Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.

    Args:
        nums (array): an array of integers
    
    Returns:
        int: maximum amount of money that can be robbed
"""
    
def rob(nums):
    if len(nums) == 1:
        return nums[0]
    
    def rob_linear(houses):
        prev2, prev1 = 0, 0
        for h in houses:
            # The logic for 0 or 1 houses is naturally handled by the loop
            prev2, prev1 = prev1, max(prev1, prev2 + h)
        return prev1
    
    # Still the correct logic: compare excluding the first vs. excluding the last
    return max(rob_linear(nums[1:]), rob_linear(nums[:-1]))



# Example usage
nums = [2,3,2]
print(rob(nums))