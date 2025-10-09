"""You are given an array of integers nums, there is a sliding window of size k which is moving from the very left of the array to the very right. You can only see the k numbers in the window. Each time the sliding window moves right by one position.

Return the max sliding window."""

from collections import deque

from collections import deque

def maxSlidingWindow(nums, k):
    n = len(nums)
    dq = deque()
    res = []

    for i in range(n):
        # Remove elements from the end that are smaller than the current element
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        # Add the current element's index to the deque
        dq.append(i)

        # Remove the front element if it's outside the current window
        if dq[0] <= i - k:
            dq.popleft()

        # If the window has reached size k, add the maximum to the result
        if i >= k - 1:
            res.append(nums[dq[0]])
        
    return res


# Example usage
nums = [1,3,-1,-3,5,3,6,7]
k = 3
print(maxSlidingWindow(nums, k))