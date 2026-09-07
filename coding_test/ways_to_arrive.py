"""
You are in a city that consists of n intersections numbered from 0 to n - 1 with bi-directional roads between some intersections. The inputs are generated such that you can reach any intersection from any other intersection and that there is at most one road between any two intersections.

You are given an integer n and a 2D integer array roads where roads[i] = [ui, vi, timei] means that there is a road between intersections ui and vi that takes timei minutes to travel. You want to know in how many ways you can travel from intersection 0 to intersection n - 1 in the shortest amount of time.

Return the number of ways you can arrive at your destination in the shortest amount of time. Since the answer may be large, return it modulo 109 + 7."""

"""When running Dijkstra:

dist[x] = shortest time to reach node x

ways[x] = number of ways to reach node x with dist[x]

When relaxing an edge:

If we find a shorter path → update dist and copy ways

If we find an equal shortest path → add ways

🧩 Step-by-step Logic
Initialization
dist[0] = 0
ways[0] = 1   (1 way to be at start)
all other dist = infinity

For each edge relaxation

From node u → v with cost t:

Shorter path found

if dist[u] + t < dist[v]:
    dist[v] = dist[u] + t
    ways[v] = ways[u]


Another shortest path found

elif dist[u] + t == dist[v]:
    ways[v] += ways[u]


Always mod by 10^9 + 7.

✅ Correctly Why This Works

Dijkstra guarantees nodes are processed in increasing shortest distance

By the time we reach a node, we already know:

shortest distance

how many ways achieve that distance

No overcounting, no missing paths"""
# dist[x] is the shortest time to reach node x
# ways[x] is the number of ways
import heapq
from collections import defaultdict


def countPaths(n: int, roads: list[list[int]]) -> int:
    MOD = 10 ** 9 + 7
    
    graph = defaultdict(list)
    for u, v, time in roads:
        graph[u].append((v, time))
        graph[v].append((u, time))
        
    # Dijkstra
    dist = [float('inf')] * n
    ways = [0] * n
    
    dist[0] = 0
    ways[0] = 1
    
    min_heap = [(0, 0)] # (time, node)
    
    while min_heap:
        curr_time, u = heapq.heappop(min_heap)
        
        # Skip outdated entrie
        if curr_time > dist[u]:
            continue
        
        for v, t in graph[u]:
            new_time = curr_time + t
            
            # Found shorter path
            if new_time < dist[v]:
                dist[v] = new_time
                ways[v] = ways[u]
                heapq.heappush(min_heap, (new_time, v))
                
            # Found another shorter path
            elif new_time == dist[v]:
                ways[v] = (ways[v] + ways[u]) % MOD
        
    return ways[n - 1]

n = 7
roads = [[0,6,7],[0,1,2],[1,2,3],[1,3,3],[6,3,3],[3,5,1],[6,5,1],[2,5,1],[0,4,5],[4,6,2]]
print(countPaths(n, roads))

# Check path with max probability