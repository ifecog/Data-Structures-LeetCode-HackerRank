"""You have an undirected, connected graph of n nodes labeled from 0 to n - 1. You are given an array graph where graph[i] is a list of all the nodes connected with node i by an edge.

Return the length of the shortest path that visits every node. You may start and stop at any node, you may revisit nodes multiple times, and you may reuse edges."""

from collections import deque


def shortestPathLength(graph):
    n = len(graph)
    full_mask = (1 << n) - 1
    
    # Start BFS from every node simultaneously
    queue = deque()
    seen = set()
    for i in range(n):
        mask = 1 << i
        queue.append((i, mask, 0))
        seen.add((i, mask))
    
    while queue:
        node, mask, dist = queue.popleft()
        
        if mask == full_mask:
            return dist
        
        for neighbor in graph[node]:
            new_mask = mask | (1 << neighbor)
            state = (neighbor, new_mask)
            
            if state not in seen:
                seen.add(state)
                queue.append((neighbor, new_mask, dist + 1))
    
    return -1

graph = [[1,2,3],[0],[0],[0]]
print(shortestPathLength(graph))

# def shortestPathLength(graph):
#     n = len(graph)
#     queue = deque()
#     seen = set()
    
#     # Start BFS from every node
#     for i in range(n):
#         state = (i, frozenset([i]))
#         queue.append((i, frozenset([i]), 0)) # (node, visited, dist)
#         seen.add(state)
    
#     while queue:
#         node, visited, distance = queue.popleft()
        
#         if len(visited) == n:
#             return distance
    
#         for neighbor in graph[node]:
#             new_visited = visited | {neighbor}
#             state = (neighbor, new_visited)
            
#             if state not in seen:
#                 seen.add(state)
#                 queue.append((neighbor, new_visited, distance + 1))
                
#     return -1
                
# graph = [[1,2,3],[0],[0],[0]]
# print(shortestPathLength(graph))
