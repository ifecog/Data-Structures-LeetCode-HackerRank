"""There is a tree (i.e. a connected, undirected graph with no cycles) consisting of n nodes numbered from 0 to n - 1 and exactly n - 1 edges.

You are given a 0-indexed integer array vals of length n where vals[i] denotes the value of the ith node. You are also given a 2D integer array edges where edges[i] = [ai, bi] denotes that there exists an undirected edge connecting nodes ai and bi.

A good path is a simple path that satisfies the following conditions:

The starting node and the ending node have the same value.
All nodes between the starting node and the ending node have values less than or equal to the starting node (i.e. the starting node's value should be the maximum value along the path).
Return the number of distinct good paths.

Note that a path and its reverse are counted as the same path. For example, 0 -> 1 is considered to be the same as 1 -> 0. A single node is also considered as a valid path."""

from collections import defaultdict


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return
        
        if self.rank[px] < self.rank[py]:
            self.parent[px] = py
        elif self.rank[px] > self.rank[py]:
            self.parent[py] = px
        else:
            self.parent[py] = px
            self.rank[px] += 1

def numberOfGoodPaths(vals, edges):
    n = len(vals)
    uf = UnionFind(n)
    
    # Group edges by the max value of their endpoints
    edges_by_val = defaultdict(list)
    for a, b in edges:
        max_val = max(vals[a], vals[b])
        edges[max_val].append((a, b))
    
    # Group nodes by value
    nodes_by_val = defaultdict(list)
    for i, val in enumerate(vals):
        nodes_by_val[val].append(i)
        
    res = 0
    
    # Process values in ascending order
    for val in sorted(nodes_by_val.keys()):
        # Union values where the max value equals the current .value
        for a, b in edges_by_val[val]:
            uf.union(a, b)
        
        # Count nodes with current value in each component
        component_count = defaultdict(int)
        for node in nodes_by_val[val]:
            root = uf.find(node)
            component_count[root] += 1
        
        # Add combinations
        for count in component_count.values():
            res += count * (count + 1) // 2
        
    return res

# Example usage
vals = [1,3,2,1,3]
edges = [[0,1],[0,2],[2,3],[2,4]]
print(numberOfGoodPaths(vals, edges))
# class UnionFind:
#     def __init__(self, n):
#         self.parent = list(range(n))
#         self.rank = [0] * n
        
#     def find(self, x):
#         if self.parent[x] != x:
#             self.parent[x] = self.find(self.parent[x])
#         return self.parent[x]
    
#     def union(self, x, y):
#         rootX, rootY = self.find(x), self.find(y)
#         if rootX == rootY:
#             return
        
#         if self.rank[rootX] < self.rank[rootY]:
#             self.parent[rootX] = rootY
#         elif self.rank[rootX] > self.rank[rootY]:
#             self.parent[rootY] = rootX
#         else:
#             self.parent[rootY] = rootX
#             self.rank[rootX] += 1
            
# def numberOfGoodPaths(vals, edges):
#     n = len(vals)
#     uf = UnionFind(n)
    
#     graph = [[] for _ in range(n)]
#     for a, b in edges:
#         graph[a].append(b)
#         graph[b].append(a)
        
#     value_to_nodes = defaultdict(list)
#     for i, val in enumerate(vals):
#         if val not in value_to_nodes:
#             value_to_nodes[val] = []
#         value_to_nodes[val].append(i)
        
#     result = 0
    
#     # Process nodes in ascending order of their values
#     for val in sorted(value_to_nodes.keys()):
#         nodes = value_to_nodes[val]
        
#         # Union nodes with current value to their neighbors with <= value
#         for node in nodes:
#             for neighbor in graph[node]:
#                 if vals[neighbor] <= val:
#                     uf.union(node, neighbor)
                    
#         # Count nodes with current value in each component
#         component_count = {}
#         for node in nodes:
#             root = uf.find(node)
#             component_count[root] = component_count.get(root, 0) + 1
            
#         # Add paths: for k nodes with same value in a component,
#         # we can form k*(k+1)/2 paths (including single node paths)
#         for count in component_count.values():
#             result += count * (count + 1) // 2
            
#     return result




