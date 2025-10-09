from collections import defaultdict, deque, Counter, OrderedDict
from itertools import combinations
import heapq
from sortedcontainers import SortedList
from functools import lru_cache


def threeSumClosest(nums, target):
    nums.sort()
    n = len(nums)
    closest_sum = float('inf')
    
    for i in range(n - 2):
        left, right = i + 1, n - 1
        
        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]
            
            # Update the closest sum if the current sum is closer to the target
            if abs(current_sum - target) < abs(closest_sum - target):
                closest_sum = current_sum
            
            if current_sum == target:
                return current_sum
            elif current_sum < target:
                left += 1
            else:
                right -= 1            
    
    return closest_sum


