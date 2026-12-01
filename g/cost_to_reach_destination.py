"""Given a graph of cities, two individuals A and B residing in different cities travel to the same destination. Determine the minimum total cost required to reach the destination. can you solve this google L4 onsite question"""

import heapq
from collections import defaultdict


def dijkstra(start, graph, n):
    dist = [float('inf')] * n
    dist[start] = 0
    q = [(0, start)]
    
    while q:
        cost, node = heapq.heappop(q)
        
        if cost > dist[node]:
            continue
        
        for neigh, w in graph[node]:
            new_cost = cost + w
            if new_cost < dist[neigh]:
                dist[neigh] = new_cost
                heapq.heappush(q, (new_cost, neigh))
    
    return dist

def min_total_cost(n, edges, A, B, D):
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    
    distA = dijkstra(A, graph, n)
    print(distA)
    distB = dijkstra(B, graph, n)
    distD = dijkstra(D, graph, n)
    
    ans = float('inf')
    for M in range(n):
        ans = min(ans, distA[M] + distB[M] + distD[M])
    
    return ans


n = 6

edges = [
    (0, 1, 2),
    (0, 2, 5),
    (1, 3, 4),
    (2, 3, 1),
    (3, 4, 3),
    (4, 5, 2)
]

A = 0   # person A starts here
B = 2   # person B starts here
D = 5   # destination

print(min_total_cost(n, edges, A, B, D))