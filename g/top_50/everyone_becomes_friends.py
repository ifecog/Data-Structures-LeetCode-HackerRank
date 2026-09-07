"""There are n people in a social group labeled from 0 to n - 1. You are given an array logs where logs[i] = [timestampi, xi, yi] indicates that xi and yi will be friends at the time timestampi.

Friendship is symmetric. That means if a is friends with b, then b is friends with a. Also, person a is acquainted with a person b if a is friends with b, or a is a friend of someone acquainted with b.

Return the earliest time for which every person became acquainted with every other person. If there is no such earliest time, return -1.


Key Idea: Union-Find (DSU)
Sort logs by timestamp (because we need the earliest time).

Use Union-Find to join people (like connecting nodes in a graph).

Keep a count of connected components; start with N.

Every time we union two different components, decrease the count.

When count == 1, return the timestamp — all are connected.

If the count is never 1 after all logs, return -1.
"""

# class UnionFind:
#     def __init__(self, n):
#         self.parent = list(range(n))
#         self.rank = [1] * n
#         self.components = n
        
#     def find(self, x):
#         if self.parent[x] != x:
#             self.parent[x] = self.find(self.parent[x])
#         return self.parent[x]
    
#     def union(self, x, y):
#         rootX, rootY = self.find(x), self.find(y)
#         if rootX == rootY:
#             return False
        
#         if self.rank[rootX] < self.rank[rootY]:
#             self.parent[rootX] = rootY
#         elif self.rank[rootX] > self.rank[rootY]:
#             self.parent[rootY] = rootX
#         else:
#             self.parent[rootY] = rootX
#             self.rank[rootX] += 1
        
#         self.components -= 1
#         return True
    
# def earliestAcq(logs, n):
#     logs.sort()
#     uf = UnionFind(n)
    
#     for timestamp, a, b in logs:
#         if uf.union(a, b) and uf.components == 1:
#             return timestamp
            
#     return -1


def earliestAcq(logs, n):
    logs.sort()
    
    parent = list(range(n))
    rank = [1] * n
    components = n
    
    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    
    def union(x, y):
        nonlocal components
        
        px, py = find(x), find(y)
        if px == py:
            return False
        
        if rank[px] < rank[py]:
            parent[px] = py
        elif rank[px] > rank[py]:
            parent[py] = px
        else:
            parent[py] = px
            rank[px] += 1
        
        components -= 1
        return True
    
    for timestamp, x, y in logs:
        if union(x, y) and components == 1:
            return timestamp
    
    return -1


# Example usage
logs = [[20190101, 0, 1], 
        [20190104, 3, 4], 
        [20190107, 2, 3], 
        [20190211, 1, 5], 
        [20190224, 2, 4], 
        [20190301, 0, 3], 
        [20190312, 1, 2], 
        [20190322, 4, 5]]
n = 6

# Output: 20190301 (when all become connected)
print(earliestAcq(logs, n))