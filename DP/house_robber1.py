"""
    You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed, the only constraint stopping you from robbing each of them is that adjacent houses have security systems connected and it will automatically contact the police if two adjacent houses were broken into on the same night.

    Given an integer array nums representing the amount of money of each house, return the maximum amount of money you can rob tonight without alerting the police.
"""
    
def rob(nums):
    prev2, prev1 = 0, 0
    for num in nums:
        # The logic for 0 or 1 houses is naturally handled by the loop
        prev2, prev1 = prev1, max(prev1, prev2 + num)
    return prev1

# Example usage:
nums = [1, 2, 3, 1]
print(rob(nums))