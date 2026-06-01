"""You are given an array of events where events[i] = [startDayi, endDayi]. Every event i starts at startDayi and ends at endDayi.

You can attend an event i at any day d where startDayi <= d <= endDayi. You can only attend one event at any time d.

Return the maximum number of events you can attend."""

import heapq

def maxEvents(events: list[list[int]]) -> int:
    if not events:
        return 0
    
    events.sort()
    n = len(events)
    
    heap = []
    count = 0
    i = 0
    day = 0
    
    while i < n or heap:
        # If no events available today, jump to next event's start
        if not heap:
            day = events[i][0]
        
        # Add all events starting today
        while i < n and events[i][0] == day:
            heapq.heappush(heap, events[i][1])
            i += 1
        
        # Attend the event ending soonest
        heapq.heappop(heap)
        count += 1
        
        # Move to next day
        day += 1
        
        # Remove expired events
        while heap and heap[0] < day:
            heapq.heappop(heap)
    
    return count

print(maxEvents([[1,2],[1,2],[3,3],[1,5],[1,5]]))  # 3
