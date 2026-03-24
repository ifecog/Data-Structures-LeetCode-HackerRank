"""You are given a 0-indexed 2D integer array of events where events[i] = [startTimei, endTimei, valuei]. The ith event starts at startTimei and ends at endTimei, and if you attend this event, you will receive a value of valuei. You can choose at most two non-overlapping events to attend such that the sum of their values is maximized.

Return this maximum sum.

Note that the start time and end time is inclusive: that is, you cannot attend two events where one of them starts and the other ends at the same time. More specifically, if you attend an event with end time t, the next event must start at or after t + 1."""

def maxTwoEvents(events):
    # Sort events by start time
    events.sort()
    
    # Sort events by end time
    by_end = sorted(events, key=lambda i: i[1])
    
    best_so_far = 0
    ans = 0
    j = 0
    
    for start, end, value in events:
        # Move pointer for all events that end before this event starts
        while j < len(by_end) and by_end[j][1] < start:
            best_so_far = max(best_so_far, by_end[j][2])
            j += 1
        
        # 1. Take only this event
        ans = max(ans, value)
        
        # 2. Combine this event with the best previous non-overlapping event
        ans = max(ans, value + best_so_far)
        
    return ans