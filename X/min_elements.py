"""You are given an integer array nums and two integers limit and goal. The array nums has an interesting property that abs(nums[i]) <= limit.

Return the minimum number of elements you need to add to make the sum of the array equal to goal. The array must maintain its property that abs(nums[i]) <= limit.

Note that abs(x) equals x if x >= 0, and -x otherwise."""
import math


def minElements(nums, limit, goal):
    curr_sum = sum(nums)
    
    diff = goal - curr_sum
    if diff == 0:
        return 0
    
    abs_diff = abs(diff)
    min_elements = math.ceil(abs_diff / limit)

    return min_elements