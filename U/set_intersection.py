"""You are given a 2D integer array intervals where intervals[i] = [starti, endi] represents all the integers from starti to endi inclusively.

A containing set is an array nums where each interval from intervals has at least two integers in nums.

    For example, if intervals = [[1,3], [3,7], [8,9]], then [1,2,4,7,8,9] and [2,3,4,8,9] are containing sets.

Return the minimum possible size of a containing set."""

def minSetSize(intervals):
    # Sort intervals by their end points ascendingly
    # If end points are the same, sort by start descendingly (to prioritize tight intervals)
    # Why this sort? Because we want to process the tightest intervals first,
    # and maximize reuse of numbers.
    intervals.sort(key=lambda i: (i[1], -i[0]))
    
    result = set()
    
    for start, end in intervals:
        # Count how many numbers already in result are within the interval
        present = [x for x in result if start <= x <= end]
        
        if len(present) >= 2:
            continue # Already satisfies the condition
        
        elif len(present) == 1:
            # Add one more number: Try to pick the latest possible one
            for x in range(end, start - 1, -1):
                if x not in result:
                    result.add(x)
                    break
        
        else:
            # Need to add 2 numbers: The 2 largest possible in the interval
            added = 0
            for x in range(end, start - 1, -1):
                if x not in result:
                    result.add(x)
                    added += 1
                    if added == 2:
                        break
                    
    return len(result)
        
        
intervals = [[1,3],[3,7],[8,9]]
print(minSetSize(intervals))  # Output: 6
