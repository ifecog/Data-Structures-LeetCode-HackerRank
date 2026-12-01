"""Problem

You are given a directed dependency graph.

If there is an edge:

A → B

then A must be processed before B.

Some nodes are broken, meaning they cannot be processed.

A node that depends, directly or indirectly, on a broken node is also unavailable.

Task

Find a valid processing order for all nodes that can still be processed, while accounting for the broken nodes and their downstream dependencies.
"""
from collections import defaultdict, deque


def process_nodes(n, dependencies, broken):
    graph = defaultdict(list)
    in_degree = [0] * n
    for a, b in dependencies:
        graph[a].append(b)
        in_degree[b] += 1
    
    # Find all nodes affected by broken nodes
    unavailable = set(broken)
    queue = deque(broken)
    while queue:
        node = queue.popleft()
        for child in graph[node]:
            if child not in unavailable:
                unavailable.add(child)
                queue.append(child)
    
    # Topological sort for available nodes
    queue = deque([i for i in range(n) if i not in unavailable and in_degree[i] == 0])
    topo_order = []
    
    while queue:
        node = queue.popleft()
        topo_order.append(node)
        
        for child in graph[node]:
            if child in unavailable:
                continue
            
            in_degree[child] -= 1
            if in_degree[child] == 0:
                queue.append(child)
    
    return topo_order

n = 5
# A -> C
# B -> C
# C -> D
dependencies = [
    (0, 2),
    (1, 2),
    (2, 3),
]
broken = {1}
print(process_nodes(n, dependencies, broken))


"""Follow-up

If it is impossible to completely avoid broken nodes, find a valid path from a given source to destination that passes through the minimum possible number of broken nodes."""
def min_broken_path(graph, broken, start, target):
    INF = float("inf")
    
    dist = {node: INF for node in graph} # minimum number of broken nodes from any part from start too node
    dist[start] = 1 if start in broken else 0
    
    parent = {node: None for node in graph}
    
    queue = deque([start])
    
    while queue:
        node = queue.popleft()
        
        for neigh in graph[node]:
            cost = 1 if neigh in broken else 0
            new_dist = dist[node] + cost
            
            if new_dist < dist[neigh]:
                dist[neigh] = new_dist
                parent[neigh] = node
                
                if cost == 0:
                    queue.appendleft(neigh)
                else:
                    queue.append(neigh)
    
    if dist[target] == INF:
        return None
    
    # Reconstruct path
    path = []
    node = target
    
    while node is not None:
        path.append(node)
        node = parent[node]
        
    return path[::-1]
    

# A → B → D
# A → C → D
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": []
}
broken = {"B"}
start = "A"
target = "D"
result = min_broken_path(graph, broken, start, target)
print(result)