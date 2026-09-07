"""Imagine you are optimizing a data pipeline for a high-frequency trading feature within Google Pay. You are given an array of integers rates representing fluctuating currency transaction logs, and an integer k.You need to find the maximum value in every contiguous sliding window of size k as the window moves from the far left of the array to the right. Your function must return a list containing these maximums."""

from collections import deque


def maxSlidingWindow(rates, k):
    if not rates or k == 0:
        return []
    
    n = len(rates)
    queue = deque() # stores indices in decreasing order
    result = []
    
    for i in range(n):
        # Maintaian decreasing queue. Ensure that rates[queue[0]] has the highest value
        while queue and rates[queue[-1]] < rates[i]:
            queue.pop()
        
        # Add curren index to the queue
        queue.append(i)
        
        # Remove elements that are out of bound
        if queue[0] <= i - k:
            queue.popleft()
            
        # Record max value in the window once we have a compete window
        if i >= k - 1:
            result.append(rates[queue[0]])
         
    
    return result


rates = [1,3,-1,-3,5,3,6,7]
k = 3
print(maxSlidingWindow(rates, k))


"""Excellent. Now, instead of a fixed window size k, the window size is completely dynamic. You are given a target threshold M. You need to find the shortest contiguous sub-array where the difference between the absolute maximum and the absolute minimum element inside that sub-array is greater than or equal to M."""

def follow_up(rates, M):
    if not rates:
        return 0
    
    max_queue = deque()
    min_queue = deque()
    left = 0
    min_len = float("inf")
    
    for right in range(len(rates)):
        while max_queue and rates[max_queue[-1]] <= rates[right]:
            max_queue.pop()
        max_queue.append(right)
        
        while min_queue and rates[min_queue[-1]] >= rates[right]:
            min_queue.pop()
        min_queue.append(right)
        
        while rates[max_queue[0]] - rates[min_queue[0]] >= M:
            min_len = min(min_len, right - left + 1)
            
            if max_queue[0] == left:
                max_queue.popleft()
            if min_queue[0] == left:
                min_queue.popleft()
            
            left += 1        
        
    
    return min_len if min_len != float("inf") else -1


rates = [1, 3, -1, -3, 5, 3, 6, 7]
M = 8
print(follow_up(rates, M))