"""Given are N cities and M roads that travel between the given pair of cities and time it takes to travel that road. Also we are given a list of favourite cities L and a source city S . we have to tell the favourite city which can be reached from source city the fastest(in minimum time)"""
import heapq
from collections import defaultdict


def fastest_favourite_city(n, roads, source, favourites):
    # Step 1: Build adjacency list   
    graph = defaultdict(list)
    for u, v, time in roads:
        graph[u].append((v, time))
        graph[v].append((u, time))  # remove this line if roads are directed
    
    # Step 2: Dijkstra
    dist = [float('inf')] * n
    dist[source] = 0
    
    pq = [(0, source)]  # (time, node)
    
    while pq:
        current_time, city = heapq.heappop(pq)
        
        if current_time > dist[city]:
            continue
        
        for neighbor, travel_time in graph[city]:
            new_time = current_time + travel_time
            
            if new_time < dist[neighbor]:
                dist[neighbor] = new_time
                heapq.heappush(pq, (new_time, neighbor))
    
    # Step 3: Find fastest favourite city
    min_time = float('inf')
    result_city = None
    
    for fav in favourites:
        if dist[fav] < min_time:
            min_time = dist[fav]
            result_city = fav
    
    return result_city

    

N = 5
Roads = [[0, 1, 2], [0, 2, 4], [1, 3, 7], [2, 3, 1], [3, 4, 3]]
Source = 0
Favourites = [3, 4]
print(fastest_favourite_city(N, Roads, Source, Favourites))