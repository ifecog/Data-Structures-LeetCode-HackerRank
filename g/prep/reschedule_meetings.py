"""You are given an integer eventTime denoting the duration of an event, where the event occurs from time t = 0 to time t = eventTime.

You are also given two integer arrays startTime and endTime, each of length n. These represent the start and end time of n non-overlapping meetings, where the ith meeting occurs during the time [startTime[i], endTime[i]].

You can reschedule at most k meetings by moving their start time while maintaining the same duration, to maximize the longest continuous period of free time during the event.

The relative order of all the meetings should stay the same and they should remain non-overlapping.

Return the maximum amount of free time possible after rearranging the meetings.

Note that the meetings can not be rescheduled to a time outside the event."""

def maxFreeTime(eventTime: int, k: int, startTime: list[int], endTime: list[int]) -> int:
    n = len(startTime)
    
    # Compute gaps
    gaps = [0] * (n + 1)
    gaps[0] = startTime[0] - 0
    
    for i in range(1, n):
        gaps[i] = startTime[i] - endTime[i - 1]
    
    gaps[n] = eventTime - endTime[n - 1]
    
    # If we can reschedule all meetings
    if k >= n:
        total_busy = sum(endTime[i] - startTime[i] for i in range(n))
        return eventTime - total_busy
    
    # Sliding window over gaps
    window_size = k + 1
    curr_sum = sum(gaps[:window_size])
    max_free = curr_sum
    
    for i in range(window_size, len(gaps)):
        curr_sum += gaps[i] - gaps[i - window_size]
        max_free = max(max_free, curr_sum)
    
    return max_free

    
eventTime = 5
k = 1
startTime = [1,3]
endTime = [2,5]
# meetings = [[1, 2], [3, 5]]
print(maxFreeTime(eventTime, k, startTime, endTime))