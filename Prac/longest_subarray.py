"""Given an array of integers nums and an integer limit, return the size of the longest non-empty subarray such that the absolute difference between any two elements of this subarray is less than or equal to limit.
"""

from collections import deque

def longestSubarray(nums: list[int], limit: int) -> int:
    max_deque = deque()
    min_deque = deque()
    left = 0
    max_len = 0
    
    for right in range(len(nums)):
        # Maintain decreasing deque for maximums
        while max_deque and max_deque[-1] < nums[right]:
            max_deque.pop()
        max_deque.append(nums[right])
        
        # Maintain increasing deque for minimums
        while min_deque and min_deque[-1] > nums[right]:
            min_deque.pop()
        min_deque.append(nums[right])
        
        # Shrink window if condition is violated
        while max_deque[0] - min_deque[0] > limit:
            if max_deque[0] == nums[left]:
                max_deque.popleft()
            if min_deque[0] == nums[left]:
                min_deque.popleft()
            left += 1
            
        max_len = max(max_len, right - left + 1)
        
    return max_len

# Example usage:
nums = [8, 2, 4, 7]
limit = 4
output = longestSubarray(nums, limit)
print(output)