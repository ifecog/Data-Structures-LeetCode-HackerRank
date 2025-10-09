"""Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input."""

def merge(intervals):
    intervals.sort(key=lambda i: i[0])
    
    merged = []
    for interval in intervals:
        if not merged or interval[0] > merged[-1][1]:
            merged.append(interval)
            
        merged[-1][1] = max(merged[-1][1], interval[1])
    
    return merged

# Example usage:
intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
result = merge(intervals)
print(result)


"""Given the availability time slots arrays slots1 and slots2 of two people and a meeting duration duration, return the earliest time slot that works for both of them and is of duration duration.

If there is no common time slot that satisfies the requirements, return an empty array.

The format of a time slot is an array of two elements [start, end] representing an inclusive time range from start to end.  

It is guaranteed that no two availability slots of the same person intersect with each other. That is, for any two time slots [start1, end1] and [start2, end2] of the same person, either start1 > end2 or start2 > end1."""

def min_available_duration(slots1, slots2, duration):
    # Sort both slot lists by start time
    slots1.sort()
    slots2.sort()
    
    i = j = 0
    
    while i < len(slots1) and j < len(slots2):
        # Find the overlapping window
        start = max(slots1[i][0], slots2[j][0])
        end = min(slots1[i][1], slots2[j][1])
        
        # Check if the overlap is long enough
        if end - start >= duration:
            return [start, start + duration]
        
        # Move forward the interval with the smaller end
        if slots1[i][1] < slots2[j][1]:
            i += 1
        else:
            j += 1
            
    return []

    
# Example usage:
slots1 = [[10,50],[60,120],[140,210]]
slots2 = [[0,15],[60,70]]
duration = 8
print(min_available_duration(slots1, slots2, duration))