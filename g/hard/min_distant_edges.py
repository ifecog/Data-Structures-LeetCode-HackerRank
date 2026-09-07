"""You are given undirected and unweighted graph of uppercase nodes. Alice is at A and Bob is at B. Both need to reach at D.
Both can go in same car from common edge.
Compute the min distinct edges required for Bob and Alice to reach D.

(F is connected to D)

A -- F
| \
C -- E --D
|
B -- G -- H"""
from collections import defaultdict, deque


def minDistinctEdges(edges: list[list[str]]):
    """
    Returns the minimum number of distinct edges
    needed for Alice (A) and Bob (B) to reach D.
    """        
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    
    def bfs(start, graph):
        """
        Standard BFS that returns the shortest distance
        from 'start' to every reachable node.
        """
        dist = {}
        queue = deque([start])
        dist[start] = 0
        
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in dist:
                    dist[neighbor] = dist[node] + 1
                    queue.append(neighbor)
        
        return dist
    
    # Shortest distances from A, B, and D
    distA = bfs('A', graph)
    print(distA)
    distB = bfs('B', graph)
    distD = bfs('D', graph)
    
    ans = float('inf')
    
    # Try every node as a possible meeting point
    for node in graph:
        # Node must be reachable from A. B, and D
        if node in distA and node in distB and node in distD:
            total = distA[node] + distB[node] + distD[node]
            ans = min(ans, total)
    
    return ans


edges = [
    ("A", "C"), ("A", "F"),
    ("C", "E"), ("C", "B"),
    ("E", "D"),
    ("B", "G"), ("G", "H"),
    ("F", "D")
]
print(minDistinctEdges(edges))