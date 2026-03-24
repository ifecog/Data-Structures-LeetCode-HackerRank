"""You are given undirected and unweighted graph of uppercase nodes. Alice is at A and Bob is at B. Both need to reach at D.
Both can go in same car from common edge.
Compute the min distinct edges required for Bob and Alice to reach D.

(F is connected to D)

A -- F
| \
C -- E --D
|
B -- G -- H

Ans: 4
A-C-E-D
B-C-E-D"""

from collections import deque

def min_distinct_edges(graph, A, B, D):
    # BFS helper function to return the shortest distance from start nonde to every other node
    def bfs(start):
        dist = {node: float('inf') for node in graph}
        dist[start] = 0
        queue = deque([start])
        
        while queue:
            node = queue.popleft()
            for neigh in graph[node]:
                if dist[neigh] == float('inf'):
                    dist[neigh] = dist[node] + 1
                    queue.append(neigh)
        
        return dist
    
    # Compute shortest distance from Alice, Bobo and deestination
    distA = bfs(A)
    distB = bfs(B)
    distD = bfs(D)
    
    # Try every node as a meeting point
    ans = float('inf')
    
    for node in graph:
        # If alal 3 can reach this node
        if (distA[node] != float('inf') and
            distB[node] != float('inf') and
            distD[node] != float('inf')):
            
            total_distance = distA[node] + distB[node] + distD[node]
            ans = min(ans, total_distance)

    return ans


graph = {
    'A': ['F', 'C', 'E'],
    'F': ['A', 'D'],
    'C': ['A', 'E', 'B'],
    'E': ['C', 'D', 'A'],
    'D': ['E', 'F'],
    'B': ['C', 'G'],
    'G': ['B', 'H'],
    'H': ['G']
}
print(min_distinct_edges(graph, 'A', 'B', 'D'))