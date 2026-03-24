"""You are given an integer array nums and an integer k. Your task is to partition nums into one or more non-empty contiguous segments such that in each segment, the difference between its maximum and minimum elements is at most k.

Return the total number of ways to partition nums under this condition.

Since the answer may be too large, return it modulo 109 + 7."""

from collections import deque

def countPartitions(nums, k):
    MOD = 10**9 + 7
    n = len(nums)
    
    # ways[i] = number of ways to partition nums[:i]
    ways = [0] * (n + 1)
    ways[0] = 1
    
    min_q, max_q = deque(), deque() # increaasing and decreasing
    left = 0
    running_sum = 1 # sum of ways [left...right]
    
    for right in range(n):
        while max_q and nums[right] > max_q[-1]:
            max_q.pop()
        max_q.append(nums[right])
        
        while min_q and nums[right] < min_q[-1]:
            min_q.pop()
        min_q.append(nums[right])
        
        while max_q[0] - min_q[0] > k:
            running_sum = (running_sum - ways[left]) % MOD
            
            if nums[left] == max_q[0]:
                max_q.popleft()
            if nums[left] == min_q[0]:
                min_q.popleft()
            
            left += 1
        
        # Ways to end partition at 'right'
        ways[right+1] = running_sum
        
        # Include this position for future
        running_sum = (running_sum + ways[right+1]) % MOD
    
    return ways[n]


nums = [9,4,1,3,7]
k = 4
print(countPartitions(nums, k))