"""Given an array of intervals intervals where intervals[i] = [starti, endi], return the minimum number of intervals you need to remove to make the rest of the intervals non-overlapping.

Note that intervals which only touch at a point are non-overlapping. For example, [1, 2] and [2, 3] are non-overlapping."""

def eraseOverlapIntervals(intervals):
    intervals.sort(key=lambda i: i[0])
    
    removals = 0
    prev_end = intervals[0][1]
    
    for i in range(1, len(intervals)):
        start, end = intervals[i]
        if start < prev_end:
            removals += 1
            prev_end = min(prev_end, end)
        else:
            prev_end = end
            
    return removals

# Example usage
intervals = [[1,2],[2,3],[3,4],[1,3]]
print(eraseOverlapIntervals(intervals))