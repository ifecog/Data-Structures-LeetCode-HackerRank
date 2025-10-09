"""Given n nodes labeled from 0 to n-1 and a list of undirected edges (each edge is a pair of nodes), write a function to check whether these edges make up a valid tree."""

from collections import defaultdict, deque

def validTree(n, edges):
    if len(edges) != n - 1:
        return False
    
    # Build an adjacendy list
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
        
    visited = set()
    queue = deque([0]) # Start BFS from point 0
    
    while queue:
        node = queue.popleft()
        
        if node in visited:
            continue
        visited.add(node)
        
        # Visit all neighbor nodes
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    # The graph is valid if we've visited all nodes
    return len(visited) == n
        
    