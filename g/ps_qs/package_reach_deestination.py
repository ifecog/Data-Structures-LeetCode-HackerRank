"""Given an origin airport, destination airport, and series of flights determine whether it is possible for a package at the origin to reach the destination. A flight is represented as departure airport, arrival airport, departure time, and arrival time.
During the transportation, the time that the package leaves the airport needs to be greater than or equal to the time it arrives at the airport. Please determine whether it is possible for a package transfer from s to t. The package arrived at s at time 0.

E.g. 1
Origin: "NYC"
Destination: "SFO"
Flights: NYC → LAX, Departure: 0, Arrival: 4
LAX - SFO, Departure: 5, Arrival: 7
Output: True"""

from collections import defaultdict, deque


def canDeliver(origin, destination, flights):
    graph = defaultdict(list)
    for src, dst, dep, arr in flights:
        graph[src].append((dep, arr, dst))
        
    # Earliest arrival time at each airport
    earliest_time = {origin: 0}
    
    queue = deque([(origin, 0)]) # (airport, curr_time)
    
    while queue:
        airport, curr_time = queue.popleft()
        if airport == destination:
            return True
        
        for dep, arr, nxt in graph[airport]:
            # Can only take flight if timing works
            if dep >= curr_time:
                # If we reach the next earlier than before, update
                if nxt not in earliest_time or arr < earliest_time[nxt]:
                    earliest_time[nxt] = arr
                    queue.append((nxt, arr))
    
    return False


flights = [
    ("NYC", "LAX", 0, 4),
    ("LAX", "SFO", 5, 7)
]

print(canDeliver("NYC", "SFO", flights))  # True
