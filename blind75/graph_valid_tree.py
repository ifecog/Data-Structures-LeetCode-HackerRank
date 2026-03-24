"""Given n nodes labeled from 0 to n-1 and a list of undirected edges (each edge is a pair of nodes), write a function to check whether these edges make up a valid tree."""

from collections import defaultdict

def validTree(n, edges):
    # 1. Edge Count Check (Necessary condition for a tree)
    if len(edges) != n - 1:
        return False
    
    # 2. Build Adjacency List
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
        
    visited = set() 

    # 3. DFS to check for Cycles and Connectivity
    def has_cycle_dfs(node, parent):
        visited.add(node) 
        
        for neighbor in graph[node]:
            if neighbor == parent:
                continue # Ignore the edge back to the parent
            
            if neighbor in visited:
                return True # Found a cycle (back edge to a non-parent visited node)
            
            if has_cycle_dfs(neighbor, node):
                return True
        return False

    # Start DFS from an arbitrary node (0)
    # Since we already checked len(edges) == n - 1, 
    # we only need to check for a cycle AND that the result is fully connected.
    if has_cycle_dfs(0, -1):
        return False # Cycle detected
        
    # 4. Final Check: Ensure all nodes were visited (Connectivity)
    return len(visited) == n
    
# Example usage
n = 5
edges = [[0,1], [0,2], [0,3], [1,4]]
print(validTree(n, edges))