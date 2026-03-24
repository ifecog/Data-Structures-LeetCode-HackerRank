"""There are n cities connected by some number of flights. You are given an array flights where flights[i] = [fromi, toi, pricei] indicates that there is a flight from city fromi to city toi with cost pricei.

You are also given three integers src, dst, and k, return the cheapest price from src to dst with at most k stops. If there is no such route, return -1."""

from collections import defaultdict
import heapq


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
