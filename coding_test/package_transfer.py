"""
Flight Transfer Feasibility
You are given:

An origin airport

A destination airport

A list of flights, where each flight is described by:

Departure airport

Arrival airport

Departure time

Arrival time

A package starts at the origin airport at time 0.

The package can board a flight only if the flight's departure time is ≥ the time the package arrives at that airport.

Task
Determine whether it is possible to transfer the package from the origin airport to the destination airport under these constraints.

If possible, return True

If not possible, return False
"""
from collections import defaultdict
from heapq import heappop, heappush


def canTransfer(origin, destination, flights):
    graph = defaultdict(list)
    for dep, arr, dep_time, arr_time in flights:
        graph[dep].append((arr_time, dep_time, arr))
    
    heap = [(0, origin)]
    visited = {origin: 0} # airport: earliest arrival time
    
    while heap:
        curr_time, airport = heappop(heap)
        if airport == destination:
            # return True
            return curr_time
    
        if curr_time > visited.get(airport, float("inf")):
            continue
        
        for arr_time, dep_time, next_airport in graph[airport]:
            if dep_time >= curr_time:
                new_time = arr_time
                if new_time < visited.get(next_airport, float("inf")):
                    visited[next_airport] = new_time
                    heappush(heap, (new_time, next_airport))
    
    # return False
    return -1


# Example usage
flights = [
    ("NYC", "LAX", 0, 4),
    ("LAX", "SFO", 5, 7)
]

print(canTransfer("NYC", "SFO", flights))