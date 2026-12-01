"""You are given an array of non-overlapping intervals intervals where intervals[i] = [starti, endi] represent the start and the end of the ith interval and intervals is sorted in ascending order by starti. You are also given an interval newInterval = [start, end] that represents the start and end of another interval.

Insert newInterval into intervals such that intervals is still sorted in ascending order by starti and intervals still does not have any overlapping intervals (merge overlapping intervals if necessary).

Return intervals after the insertion.

Note that you don't need to modify intervals in-place. You can make a new array and return it."""

def insert_interval(intervals, newInterval):
    n = len(intervals)
    start, end = newInterval
    result = []
    i = 0
    
    # Add all intervals that end before the new interval starts
    while i < n and intervals[i][1] < start:
        result.append(intervals[i])
        i += 1
        
    # Merge overlapping intervals with new interval
    while i < n and intervals[i][0] <= end:
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    result.append([start, end])
    
    # Add the remaining intervals
    while i < n:
        result.append(intervals[i])
        i += 1
    return result


# Example usage
intervals = [[1,3], [6,9]]
newInterval = [2,5]

print(insert_interval(intervals, newInterval))
# Output: [[1,5],[6,9]]

