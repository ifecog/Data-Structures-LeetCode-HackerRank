""""You are given an array of events where events[i] = [startDayi, endDayi, valuei]. The ith event starts at startDayi and ends at endDayi, and if you attend this event, you will receive a value of valuei. You are also given an integer k which represents the maximum number of events you can attend.

You can only attend one event at a time. If you choose to attend an event, you must attend the entire event. Note that the end day is inclusive: that is, you cannot attend two events where one of them starts and the other ends on the same day.

Return the maximum sum of values that you can receive by attending events."""
from bisect import bisect_right
from functools import cache


def maxValue(events: list[list[int]], k: int) -> int:
    events.sort()
    n = len(events)
    starts = [e[0] for e in events]
    
    @cache
    def dp(i, remaininig):
        if i == n or remaininig == 0:
            return 0
        
        # Option 1: Skip this event entirely
        skip = dp(i+1, remaininig)
        
        # Option2: Attend this event. Then jump to the first event starting strictly after this one ends (bisect_right)
        next_i = bisect_right(starts, events[i][1])
        take = events[i][2] + dp(next_i, remaininig - 1)
        
        return max(skip, take)
    
    return dp(0, k)


events = [[1,2,4],[3,4,3],[2,3,1]]
k = 2
print(maxValue(events, k))