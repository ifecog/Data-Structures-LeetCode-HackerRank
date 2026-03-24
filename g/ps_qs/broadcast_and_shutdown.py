"""
Broadcast and Shutdown

You are given:

The name of a source router and a destination router

A mapping of router names to their 2D coordinates

A maximum broadcast range that is the same for all routers

A router can send a signal to another router if the Euclidean distance between them is less than or equal to the maximum range. A signal may be forwarded through intermediate routers.

Return true if a signal sent from the source router can reach the destination router, otherwise return false.
"""
  
from collections import deque

def canBroadcast(source, destination, routers, maxRange):
    # Edge case validation
    if source not in routers or destination not in routers:
        return False    
    if source == destination:
        return True
    
    maxRangeSq = maxRange**2
    
    # BFS without pre-building the entire graph
    visited = {source}
    queue = deque([source])
    
    while queue:
        curr = queue.popleft()
        if curr == destination:
            return True
        
        x1, y1 = routers[curr]
        
        # Check all routers from the current one
        for router_name, (x2, y2) in routers.items():
            if router_name not in visited:
                if ((x1 - x2)**2 + (y1 - y2)**2) <= maxRangeSq:
                    visited.add(router_name)
                    queue.append(router_name)
    
    return False
    

routers = {
    "A": (0, 0),
    "B": (3, 4),
    "C": (8, 0)
}
source = "A"
destination = "C"
maxRange = 5
print(canBroadcast(source, destination, routers, maxRange))
