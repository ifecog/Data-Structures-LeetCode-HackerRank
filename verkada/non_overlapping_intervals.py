"""Given an array of intervals intervals where intervals[i] = [starti, endi], return the minimum number of intervals you need to remove to make the rest of the intervals non-overlapping.

Note that intervals which only touch at a point are non-overlapping. For example, [1, 2] and [2, 3] are non-overlapping."""

def eraseOverlapIntervals(intervals):
    intervals.sort(key=lambda i: i[0])
    
    removals = 0
    last_end = intervals[0][1]
    
    for i in range(1, len(intervals)):
        start, end = intervals[i]
        
        if start < last_end:
            removals += 1
            last_end = min(last_end, end)
        else:
            last_end = end
    
    return removals



# Example
requests = [[1,3], [2,5], [4,7], [8,10]]
print(eraseOverlapIntervals(requests))
            