"""You are given an array of integers nums, there is a sliding window of size k which is moving from the very left of the array to the very right. You can only see the k numbers in the window. Each time the sliding window moves right by one position.

Return the max sliding window.
"""
from collections import deque

def maxSlidingWindow(nums, k):
    n = len(nums)
    # Queue will store INDICES (not values) of elements
    # It maintains a decreasing order of values in the window
    queue = deque()
    res = []  # To store the max for each window
    
    for i in range(n):  # i is the current index we're processing
        # STEP 1: Maintain decreasing order in queue
        # Remove indices from the back if their values are less than current element
        # This ensures queue[0] always has the maximum in current window
        while queue and nums[queue[-1]] < nums[i]:
            queue.pop()
            
        # Add current index to the queue
        queue.append(i)
        
        # STEP 2: Remove indices that are out of current window bounds
        # If the front of queue is out of the current window (i - k), remove it
        if queue[0] <= i - k:
            queue.popleft()
        
        # STEP 3: Start recording results once we have a complete window
        # We have our first complete window when i reaches k-1
        if i >= k - 1:
            # The front of queue always has the max for current window
            res.append(nums[queue[0]])
    
    return res


nums = [1,3,-1,-3,5,3,6,7]
k = 3
print(maxSlidingWindow(nums, k))