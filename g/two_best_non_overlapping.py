"""You are given a 0-indexed 2D integer array of events where events[i] = [startTimei, endTimei, valuei]. The ith event starts at startTimei and ends at endTimei, and if you attend this event, you will receive a value of valuei. You can choose at most two non-overlapping events to attend such that the sum of their values is maximized.

Return this maximum sum.

Note that the start time and end time is inclusive: that is, you cannot attend two events where one of them starts and the other ends at the same time. More specifically, if you attend an event with end time t, the next event must start at or after t + 1."""

def maxTwoEvents(events):
    # 1. Main list sorted by START time
    events_by_start = sorted(events, key=lambda x: x[0])
    print(events_by_start)
    
    # 2. Secondary list sorted by END time
    events_by_end = sorted(events, key=lambda x: x[1])
    print(events_by_end)
    
    best_so_far = 0
    j = 0
    max_sum = 0
    
    # 3. Two-pointer sweep
    for start, end, value in events_by_start:
        # Advance j for all events that end strictly before current event starts
        while j < len(events_by_end) and events_by_end[j][1] < start:
            best_so_far = max(best_so_far, events_by_end[j][2])
            j += 1
        
        # Consider taking just this event, or this event + the best valid prior event
        max_sum = max(max_sum, value, value + best_so_far)
        
    return max_sum


events = [[1,3,2],[4,5,2],[2,4,3]]
print(maxTwoEvents(events))