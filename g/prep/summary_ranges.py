"""You are given a sorted unique integer array nums.

A range [a,b] is the set of all integers from a to b (inclusive).

Return the smallest sorted list of ranges that cover all the numbers in the array exactly. That is, each element of nums is covered by exactly one of the ranges, and there is no integer x such that x is in one of the ranges but not in nums.

Each range [a,b] in the list should be output as:

"a->b" if a != b
"a" if a == b"""

def summaryRanges(nums):
    if not nums:
        return []
    
    n = len(nums)
    res = []
    i = 0
    
    while i < n:
        start = nums[i]
        
        # Find end of consecutive sequence
        while i + 1 < n and nums[i+1] == nums[i] + 1:
            i += 1
        end = nums[i]
        
        if start == end:
            res.append(f"{start}")
        else:
            res.append(f"{start} -> {end}")
        
        i += 1
    
    return res

nums = [0,1,2,4,5,7]
print(summaryRanges(nums))


import bisect

def rangeOverlayCount(intervals: list[list[int]], queries: list[int]) -> list[int]:
    if not intervals or not queries:
        return []
    
    starts = sorted(s for s, _ in intervals)
    ends = sorted(e for _, e in intervals)
    
    res = []
    for num in queries:
        start_idx = bisect.bisect_right(starts, num)
        end_idx = bisect.bisect_left(ends, num)
        res.append(start_idx - end_idx)
    return res

# intervals = [[1,4],[2,5],[7,10]]
# queries = [2,6,8]
# print(rangeOverlayCount(intervals, queries))


def maxFreeTime(eventTime, startTime, endTime, k):
    n = len(startTime)
    
    gaps = [0] * (n + 1)
    gaps[0] = startTime[0] - 0
    for i in range(1, n):
        gaps[i] = startTime[i] - endTime[i-1]
    gaps[n] = eventTime - endTime[n-1]
    
    if k >= n:
        total_busy = sum(endTime[i] - startTime[i] for i in range(n))
        return eventTime - total_busy
    
    window_size = k + 1
    curr_sum = sum(gaps[:window_size])
    max_free = curr_sum
    
    for i in range(window_size, len(gaps)):
        curr_sum += gaps[i] - gaps[i - window_size]
        if curr_sum > max_free:
            max_free = curr_sum
    
    return max_free
