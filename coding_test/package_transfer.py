"""
You are given:

An origin airport and a destination airport, and

A list of flights.

Each flight is described by:

A departure airport,

An arrival airport,

A departure time, and

An arrival time.

A package starts at the origin airport at time 0.
It can only board a flight if the flight’s departure time is greater than or equal to the time the package arrives at that airport.

Your task is to determine whether it is possible to transfer the package from the origin airport to the destination airport under these constraints.

If it’s possible, return True; otherwise, return False.
"""
from collections import defaultdict, deque

def canTransfer(origin, destination, flights):
    # Build adjacency list (airport: (dep_time, arr_time, next_airport)])
    graph = defaultdict(list)
    for dep, arr, dep_time, arr_time in flights:
        graph[dep].append((dep_time, arr_time, arr))

    # Sort by departure time for each aiport
    for airport in graph:
        graph[airport].sort()
    
    # Queue: (current_airport, current_time)
    queue = deque([(origin, 0)])
    # Keep track of the ealiest known arrival time at each airport
    visited = {origin: 0}
    
    while queue:
        curr_airport, curr_arr_time = queue.popleft()
        if curr_airport == destination:
            return True # return arrival_time
        
        for next_dep_time, next_arr_time, next_airport in graph[curr_airport]:
            if next_dep_time >= curr_arr_time:
                # If we haven't visited next airport or found earlier arrival time
                if next_airport not in visited or next_arr_time < visited[next_airport]:
                    visited[next_airport] = next_arr_time
                    queue.append((next_airport, next_arr_time))
    
    return False # return -1
    

# Example usage
flights = [
    ("NYC", "LAX", 0, 4),
    ("LAX", "SFO", 5, 7)
]

print(canTransfer("NYC", "SFO", flights))