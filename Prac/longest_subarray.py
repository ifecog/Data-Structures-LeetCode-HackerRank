from collections import deque

def longest_subarray(nums, limit):
    """Given an array of integers nums and an integer limit, return the size of the longest non-empty subarray such that the absolute difference between any two elements of this subarray is less than or equal to limit.

    Args:
        nums (int): an array of integers
        limit (int): a limiting integer
    """
    # This is solved using the sliding window approach
    
    # Double ended queues to store the min and max values of the current window
    max_q = deque()
    min_q = deque()
    
    left = 0
    max_length = 0
    
    for right in range(len(nums)):
        # Maintain the max queue in decreasing order
        while max_q and nums[right] > max_q[-1]:
            max_q.pop()
        max_q.append(nums[right])
        
        # Maintain the min queue in increasing order
        while min_q and nums[right] < min_q[-1]:
            min_q.pop()
        min_q.append(nums[right])
        
        # If the difference between the max queue and the min queue exceeds the limit, shrink the window
        while max_q[0] - min_q[0] > limit:
            if max_q[0] == nums[left]:
                max_q.popleft()
            if min_q[0] == nums[left]:
                min_q.popleft()
            left += 1
            
        max_length = max(max_length, right - left + 1)
        
    return max_length

# Example usage:
nums = [8, 2, 4, 7]
limit = 4
output = longest_subarray(nums, limit)
print(output)