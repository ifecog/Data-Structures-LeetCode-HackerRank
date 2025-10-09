"""Given an undirected graph represented as an adjacency list graph where graph[i] is a list of nodes connected to node i, and an array of edges edges where edges[i] = [ai, bi] represents an edge between nodes ai and bi, find the smallest set of new edges needed to make the graph fully connected (i.e., there is a path between every pair of nodes). Return -1 if impossible.
Example:
Input: n = 4, graph = [[1,2],[0,2],[0,1,3],[2]], edges = [[0,1],[0,2],[1,2],[2,3]]
Output: 0
Explanation: The graph is already fully connected."""

from collections import defaultdict, deque

def makeConnected(n, edges):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
        
    visited = [False] * n
    
    # DFS function to find components
    def dfs(node, comp):
        stack = [node]
        visited[node] = True
        comp.append(node)
        
        while stack:
            current = stack.pop()
            for neighbor in graph[current]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    comp.append(neighbor)
                    stack.append(neighbor)
                    
    components = []
    for i in range(n):
        if not visited[i]:
            comp = []
            dfs(i, comp)
            components.append(comp)
            
    k = len(components)
    if k == 1:
        return []
    
    reps = [comp[0] for comp in components]
    new_edges = []
    for i in range(1, k):
        new_edges.append([reps[0], reps[i]])
        
    return new_edges if len(new_edges) == k - 1 else -1


# Example
n = 6
edges = [[0,1],[0,2],[3,4]]
print(makeConnected(n, edges)) 