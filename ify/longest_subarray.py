"""Given an array of integers nums and an integer limit, return the size of the longest non-empty subarray such that the absolute difference between any two elements of this subarray is less than or equal to limit.

    Args:
        nums (int): an array of integers
        limit (int): a limiting integer
"""

from collections import deque

def longestSubarray(nums, limit):
    # This is solve using the sliding window approach
    if not nums:
        return 0
    
    # queues to store the min and max values of the current window
    max_queue, min_queue = deque(), deque()
    left = 0
    max_length = 0
    
    for right in range(len(nums)):
        # Maintain max_queue in increasing order
        while max_queue and nums[right] > max_queue[-1]:
            max_queue.pop()
        max_queue.append(nums[right])

        # Maintaing min_queue in decreasing order
        while min_queue and nums[right] < min_queue[-1]:
            min_queue.pop()
        min_queue.append(nums[right])
        
        # If the difference between the max_queue and the min_queue exceeds k, shrink the window from the left
        while max_queue[0] - min_queue[0] > limit:
            if nums[left] == max_queue[0]:
                max_queue.popleft()
            if nums[left] == min_queue[0]:
                min_queue.popleft()
            left += 1
            
        # Update the max_length
        max_length = max(max_length, right - left + 1) 
    
    return max_length

# Example usage:
nums = [8, 2, 4, 7]
limit = 4
output = longestSubarray(nums, limit)
print(output)
