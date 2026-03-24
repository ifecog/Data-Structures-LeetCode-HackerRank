"""You are given an integer eventTime denoting the duration of an event. You are also given two integer arrays startTime and endTime, each of length n.

These represent the start and end times of n non-overlapping meetings that occur during the event between time t = 0 and time t = eventTime, where the ith meeting occurs during the time [startTime[i], endTime[i]].

You can reschedule at most one meeting by moving its start time while maintaining the same duration, such that the meetings remain non-overlapping, to maximize the longest continuous period of free time during the event.

Return the maximum amount of free time possible after rearranging the meetings.

Note that the meetings can not be rescheduled to a time outside the event and they should remain non-overlapping.

Note: In this version, it is valid for the relative ordering of the meetings to change after rescheduling one meeting."""

def maxFreeTime(eventTime, startTime, endTime):
    n = len(startTime)
    
    # Compute gaps
    gaps = [0] * (n + 1)
    gaps[0] = startTime[0] = 0
    for i in range(1, n):
        gaps[i] = startTime[i] - endTime[i - 1]
    gaps[n] = eventTime - endTime[n - 1]
    
    # Base case: no rescheduling
    max_free = max(gaps)
    
    # Precompute prefix and suffix min gaps
    prefix_min = [0] * (n + 1)
    suffix_min = [0] * (n + 1)
    
    prefix_min[0] = gaps[0]
    for i in range(1, n + 1):
        prefix_min[i] = min(prefix_min[i - 1], gaps[i])
        
    suffix_min[n] = gaps[n]
    for i in range(n - 1, -1, -1):
        suffix_min[i] = min(suffix_min[i + 1], gaps[i])
    
    # Try moving each meeting
    for i in range(n):
        duration = endTime[i] - startTime[i]
        
        # Merge adjacent gaps by removing meeting i
        