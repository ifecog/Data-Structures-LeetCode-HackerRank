"""You're given n items, each with a weight and a value, and a knapsack with capacity W. Determine the maximum total value you can carry without exceeding the weight capacity. Each item can be taken at most once (you can't take a fraction of an item)."""

import unittest
from functools import cache


def knapsack(weights, values, W):
    # dp[w] is the maxiimum total value you can carry without exceeding the weight capacity
    # transition
    # dp[w] = dp[w - weights[i]] + values[i]
    n = len(weights)
    dp = [0] * (W + 1)
    
    for i in range(n):
        for w in range(W, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
            
    return dp[W]


def knapsackMemo(weights: list[int], values: list[int], W: int) -> int:
    n = len(weights)
    
    # dp(i, remaining_capacity) is the maximum value obtainable using items i...n-1 with remaining capacity left
    
    @cache
    def dp(i, remaining):
        # No items left
        if i == n:
            return 0
        if remaining == 0:
            return 0
        
        # Skip current item
        skip = dp(i + 1, remaining)
        
        # Take current_item if possible
        take = 0
        if weights[i] <= remaining:
            take = values[i] + dp(i + 1, remaining - weights[i])
        
        return max(skip, take)
    
    return dp(0, W)        


def knapsackBrute(weights: list[int], values: list[int], W: int) -> int:
    n = len(weights)
    max_value = float("-inf")
    
    def backtrack(i, curr_weight, curr_value):
        nonlocal max_value
        
        if i == n: # Base case: processed all items
            max_value = max(max_value, curr_value)
            return
        
        # Skip the current
        backtrack(i+1, curr_weight, curr_value)
        
        # Take current item if it fits
        if curr_weight + weights[i] <= W:
            backtrack(i+1, curr_weight + weights[i], curr_value + values[i])
    
    backtrack(0, 0, 0)
    return max_value



weights = [1, 3, 4, 5]
values = [1, 4, 5, 7]
W = 7
print(knapsack(weights, values, W))

# class TestKnapsack(unittest.TestCase):
#     def test_given_sample(self):
#         weights = [1, 3, 4, 5]
#         values = [1, 4, 5, 7]
#         W = 7
#         self.assertEqual(knapsack(weights, values, W), 9)
        
# if __name__ == "__main__":
#     unittest.main()