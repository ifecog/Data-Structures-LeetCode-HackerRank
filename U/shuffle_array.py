"""Given an integer array nums, design an algorithm to randomly shuffle the array. All permutations of the array should be equally likely as a result of the shuffling.

Implement the Solution class:

    Solution(int[] nums) Initializes the object with the integer array nums.
    int[] reset() Resets the array to its original configuration and returns it.
    int[] shuffle() Returns a random shuffling of the array.
"""

import random

class Solution:
    def __init__(self, nums):
        self.original = list(nums)
        self.array = list(nums) # Working copy
        
    def reset(self):
        self.array = list(self.original)
        return self.array
    
    def shuffle(self):
        n = len(self.array)
        for i in range(n - 1, 0, -1):
            j = random.randint(0, i)
            self.array[i], self.array[j] = self.array[j], self.array[i]
        return list(self.array)
    

# Example usage
solution = Solution([1, 2, 3])
print(solution.shuffle())  # e.g., [3, 1, 2]
print(solution.reset())    # [1, 2, 3]
print(solution.shuffle())  # e.g., [2, 3, 1]