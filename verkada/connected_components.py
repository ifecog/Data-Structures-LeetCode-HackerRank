"""Given n nodes labeled from 0 to n - 1 and a list of undirected edges (each edge is a pair of nodes), write a function to find the number of connected components in an undirected graph."""

# Solve with DSU

def countComponents(n, edges):
    # Initially, each node is its own parent (disjoint set)
    parent = [i for i in range(n)]

    # Find function with path compression
    def find(u):
        # If u is not the root, recursively find its root and compress the path
        if parent[u] != u:
            parent[u] = find(parent[u])  # Path compression
        return parent[u]

    # Union function to connect two components
    def union(u, v):
        rootU, rootV = find(u), find(v)
        if rootU != rootV:
            parent[rootV] = rootU # Merge root_v into root_u’s set

    # Union all nodes that are connected by edges
    for u, v in edges:
        union(u, v)
        
    print(parent)
    # Find the root of each node and add to a set to count unique components
    roots = set()
    for i in range(n):
        roots.add(find(i))

    print(roots)
    return len(roots)  # The number of unique roots = number of connected components
    

n = 5
edges = [[0,1],[1,2],[2,3],[3,0],[1,4],[4,2]]
print(countComponents(n, edges))