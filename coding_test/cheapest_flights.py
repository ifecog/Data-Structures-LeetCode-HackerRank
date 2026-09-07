"""There are n cities connected by some number of flights. You are given an array flights where flights[i] = [fromi, toi, pricei] indicates that there is a flight from city fromi to city toi with cost pricei.

You are also given three integers src, dst, and k, return the cheapest price from src to dst with at most k stops. If there is no such route, return -1."""

from collections import defaultdict
import heapq
from heapq import heappush, heappop


def findCheapestPrice(n, flights, src, dst, k):
    graph = defaultdict(list)
    for u, v, w in flights:
        graph[u].append((v, w)) # edge u -> v with cost w
        
    # Min-heap to track (cost_so_far, current_node, stops_used)
    heap = [(0, src, 0)]
    
    # Dictionary to store the minimum cost for (node, stops)
    # This helps to avoid redundant exploration
    dist = {(src, 0): 0}
    
    while heap:
        cost, node, stops = heapq.heappop(heap)
        if node == dst:
            return cost
        
        if stops > k:
            continue
        
        for neigh, price in graph[node]:
            new_cost = cost + price
            
            # Only proceed if this path is better than the previos known
            if (neigh, stops + 1) not in dist or new_cost < dist[(neigh, stops + 1)]:
                dist[(neigh, stops + 1)] = new_cost
                heapq.heappush(
                    heap,
                    (new_cost, neigh, stops + 1)
                )
    
    return -1


n = 4
flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
src = 0
dst = 3
k = 1

print(findCheapestPrice(n, flights, src, dst, k))


def findFastestRouteWithTransfers(shuttle_paths, start_building, dest_building, max_transfers):
    if start_building == dest_building:
        return 0
    
    graph = defaultdict(list)
    for u, v, cost in shuttle_paths:
        graph[u].append((v, cost))
    
    heap = [(0, start_building, 0)]
    min_costs = {(start_building, 0): 0}
    
    while heap:
        current_cost, node, stops = heappop(heap)
        if node == dest_building:
            return current_cost
        
        for next_node, next_cost in graph[node]:
            new_cost = current_cost + next_cost
            new_stops = stops + 1
            actual_transfers = new_stops - 1
            
            if actual_transfers <= max_transfers:
                state = (next_node, actual_transfers)
                if new_cost < min_costs.get(state, float("inf")):
                    min_costs[state] = new_cost
                    heappush(heap, (new_cost, next_node, new_stops))
                          
    return -1


paths = [
    ("A", "B", 10),
    ("A", "C", 15),
    ("B", "D", 12),
    ("C", "D", 5),
    ("D", "E", 3),
    ("C", "E", 20)
]

print(findFastestRouteWithTransfers(paths, "A", "E", 1))