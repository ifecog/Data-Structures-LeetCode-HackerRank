"""You're given n items, each with a weight and a value, and a knapsack with capacity W. Determine the maximum total value you can carry without exceeding the weight capacity. Each item can be taken at most once (you can't take a fraction of an item)."""

import unittest
from functools import lru_cache

def knapsack(weights: list[int], values: list[int], W: int) -> int:
    n = len(weights)
    
    # dp(i, remaining_capacity) is the maximum value obtainable using items i...n-1 with remaining capacity left
    
    @lru_cache(None)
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
    # Brute force approach
    n = len(weights)
    max_value = 0
    
    def backtrack(idx, current_weight, current_value):
        nonlocal max_value
        
        # Base case: processed all items
        if idx == n:
            max_value = max(max_value, current_value)
            return
        
        # Option 1: Skip the current .items()
        backtrack(idx + 1, current_weight, current_value)
        
        # Option 2: Take current item if it fits
        if current_weight + weights[idx] <= W:
            backtrack(idx + 1, current_weight + weights[idx], current_value + values[idx])
    
    
    backtrack(0, 0, 0)
    return max_value


weights = [1, 3, 4, 5]
values = [1, 4, 5, 7]
W = 7
print(knapsack(weights, values, W))

class TestKnapsack(unittest.TestCase):
    def test_given_sample(self):
        weights = [1, 3, 4, 5]
        values = [1, 4, 5, 7]
        W = 7
        self.assertEqual(knapsack(weights, values, W), 9)
        
if __name__ == "__main__":
    unittest.main()