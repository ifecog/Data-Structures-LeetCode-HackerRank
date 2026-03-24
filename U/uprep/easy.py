from collections import defaultdict, deque, Counter, OrderedDict
from sortedcontainers import SortedList
from functools import lru_cache
import random
import bisect
import heapq
import random
import itertools
import math


def minCostII(costs):
    if not costs:
        return 0
    
    n, k = len(costs), len(costs[0])
    
    prev_min, prev_sec_min, prev_min_idx = 0, 0, -1
    
    for i in range(n):
        curr_min, curr_sec_min, curr_min_idx = float('inf'), float('inf'), -1
        
        for j in range(k):
            cost = cost[i][j] + (prev_sec_min if j == prev_min_idx else prev_min)
            
            if cost < curr_min:
                curr_sec_min, curr_min = curr_min, cost
                curr_min_idx = j
            elif cost < curr_sec_min:
                curr_sec_min = cost
        
        prev_min, prev_sec_min, prev_min_idx = curr_min, curr_sec_min, curr_min_idx
    
    return prev_min  



def maxCoins(nums):
    nums = [1] + nums + [1]
    n = len(nums)
    
    dp = [[0] * n for _ in range(n)]
    
    for length in range(1, n - 1):
        for i in range(1, n - length):
            j = i + length - 1
            
            for k in range(i, j + 1):
                coins = dp[i][k - 1] + (nums[i - 1] * nums[k] * nums[j + 1]) + dp[k + 1][j]
                dp[i][j] = max(dp[i][j], coins)
                
    return dp[1][n - 2]