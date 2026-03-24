"""
Problem: Count Connected Groups

You’re given an array connections of length n.

For every index i, connections[i] indicates a connection between node i and node connections[i].

Treat all connections as bidirectional.

Return the number of connected components.

Function Signature
def countGroups(connections: List[int]) -> int

Example
connections = [1, 2, 0, 4]
Output: 2


Explanation

Nodes {0,1,2} form one connected component

Nodes {3,4} form another

Follow-ups

DFS vs Union-Find — tradeoffs?

How does your approach handle cycles?

What if the graph is extremely large?"""

def countComponents(connections: list[int]) -> int:
    n = len(connections)
    parent = list(range(n))
    
    def find(u):
        if parent[u] != u:
            parent[u] = find(parent[u])
        return parent[u]
    
    def union(u, v):
        pu, pv = find(u), find(v)
        if pu != pv:
            parent[pv] = pu
    
    for i in range(n):
        if 0 <= connections[i] < n:
            union(i, connections[i])
    
    roots = set()
    for i in range(n):
        roots.add(find(i))
    
    return len(roots)

connections = [1, 2, 0, 4]
# Output: 2
print(countComponents(connections))