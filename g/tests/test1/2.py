"""Problem: Maximum Non-Overlapping Meetings

You are given a list of meetings, where each meeting is represented as:

[start_time, end_time]


You can attend a meeting if it does not overlap with another meeting you’ve already chosen.

Return the maximum number of meetings you can attend.

Function Signature
def maxMeetings(meetings: List[List[int]]) -> int

Example
meetings = [[1, 3], [2, 4], [3, 5], [6, 8]]
Output: 3


One optimal selection

[1,3], [3,5], [6,8]

Notes

Meetings that end at time t do not overlap with meetings that start at t.

Meetings are not sorted.

Follow-ups

Why is your greedy choice optimal?

Can you prove correctness?

What happens if meetings have weights (importance)?"""
def maxMeetings(meetings: list[list[int]]) -> int:
    if not meetings:
        return 0
    
    meetings.sort(key=lambda i: i[1])
    
    last_end = meetings[0][1]
    count = 1
    
    for start, end in meetings[1:]:
        if start >= last_end:
            count += 1
            last_end = end
    
    return count

meetings = [[1, 3], [2, 4], [3, 5], [6, 8]]
print(maxMeetings(meetings))


"""Now each job has a priority value. Return the subset of non-overlapping jobs that maximizes total priority (not just count)"""

import bisect

def maxPriority(jobs):
    if not jobs:
        return 0
    
    # Sort jobs by end time
    jobs.sort(key=lambda x: x[1])
    
    # dp[i] = (end_time, max_priority achievable with jobs ending at or before this time)
    # We maintain this as parallel arrays for efficient binary search
    dp_end = [0]
    dp_priority = [0]
    
    for start, end, priority in jobs:
        # Find the latest job that doesn't overlap with current job
        idx = bisect.bisect_right(dp_end, start) - 1
        
        # Option 1: Include current job
        include_priority = dp_priority[idx] + priority
        
        # Option 2: Exclude current job (keep best so far)
        exclude_priority = dp_priority[-1]
        
        # Only add new state if including this job is better
        if include_priority > exclude_priority:
            dp_end.append(end)
            dp_priority.append(include_priority)
        # If not better, we implicitly continue with exclude_priority
        # (it's already at dp_priority[-1])
    
    return dp_priority[-1]

test = [[1, 3, 5], [2, 4, 8], [3, 5, 6]]
print(maxPriority(test)) 
    

def jobScheduling(startTime, endTime, profit):
    jobs = sorted(zip(startTime, endTime, profit), key=lambda i: i[1])
    
    dp_end = [0]
    dp_profit = [0]
    
    for s, e, p in jobs:
        idx = bisect.bisect_right(dp_end, s) - 1
        
        include_profit = dp_profit[idx] + p
        exclude_profit = dp_profit[-1]
        
        if include_profit > exclude_profit:
            dp_end.append(e)
            dp_profit.append(include_profit)
    
    return dp_profit[-1]

import heapq

def maxEvents(events):
    if not events:
        return 0
    
    events.sort()
    n = len(events)
    
    heap = []
    day = 0
    i = 0
    count = 0
    
    while i < n or heap:
        # If no event is available today, jump to the next event's start
        if not heap:
            day = events[i][0]
        
        # Add all events starting today
        while i < n and events[i][0] == day:
            heapq.heappush(heap, events[i][1])
            i += 1
        
        # Attend the event ending soonest
        heapq.heappop(heap)
        count += 1
        
        # Move to thte next day
        day += 1
        
        # Remove expired events
        while heap and heap[0] < day:
            heapq.heappop(heap)
    
    return count

events = [[1,2],[2,3],[3,4]]
print(maxEvents(events))