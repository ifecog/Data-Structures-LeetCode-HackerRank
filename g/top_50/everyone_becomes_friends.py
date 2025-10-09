"""In a social group, there are N people, with unique integer ids from 0 to N-1.

We have a list of logs, where each logs[i] = [timestamp, id_A, id_B] contains a non-negative integer timestamp, and the ids of two different people.

Each log represents the time in which two different people became friends.  Friendship is symmetric: if A is friends with B, then B is friends with A.

Let's say that person A is acquainted with person B if A is friends with B, or A is a friend of someone acquainted with B.

Return the earliest time for which every person became acquainted with every other person. Return -1 if there is no such earliest time.


✅ Key Idea: Union-Find (DSU)
Sort logs by timestamp (because we need the earliest time).

Use Union-Find to join people (like connecting nodes in a graph).

Keep a count of connected components; start with N.

Every time we union two different components, decrease the count.

When count == 1, return the timestamp — all are connected.

If the count is never 1 after all logs, return -1.
"""

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n
        self.components = n
        
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        rootX, rootY = self.find(x), self.find(y)
        if rootX == rootY:
            return False
        
        if self.rank[rootX] < self.rank[rootY]:
            self.parent[rootX] = rootY
        elif self.rank[rootX] > self.rank[rootY]:
            self.parent[rootY] = rootX
        else:
            self.parent[rootY] = rootX
            self.rank[rootX] += 1
        
        self.components -= 1
        return True
    
def earliestAcq(logs, n):
    logs.sort()
    uf = UnionFind(n)
    
    for time, a, b in logs:
        if uf.union(a, b):
            if uf.components == 1:
                return time
            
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