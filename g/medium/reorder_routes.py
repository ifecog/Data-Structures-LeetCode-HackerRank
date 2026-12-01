"""There are n cities numbered from 0 to n - 1 and n - 1 roads such that there is only one way to travel between two different cities (this network form a tree). Last year, The ministry of transport decided to orient the roads in one direction because they are too narrow.

Roads are represented by connections where connections[i] = [ai, bi] represents a road from city ai to city bi.

This year, there will be a big event in the capital (city 0), and many people want to travel to this city.

Your task consists of reorienting some roads such that each city can visit the city 0. Return the minimum number of edges changed.

It's guaranteed that each city can reach city 0 after reorder."""

from collections import defaultdict, deque


def minReorder(n: int, connections: list[list[int]]) -> int:
    """Idea:
    Build an adjacency list: u: (v, i)
    i = 1 if direction needs to be reversed else 0
    """
    graph = defaultdict(list)
    for u, v in connections:
        graph[u].append((v, 1))
        graph[v].append((u, 0))
        
    visited = set()
    
    def dfs(city):
        visited.add(city)
        changes = 0
        
        for neigh, cost in graph[city]:
            if neigh not in visited:
                # Add cost if this edge needs to be reversed
                changes += cost + dfs(neigh)
        
        return changes
    
    return dfs(0)

n = 6
connections = [[0,1],[1,3],[2,3],[4,0],[4,5]]
print(minReorder(6, connections))


# Follow up... to reach a particuclar node e.g. 2

def minReorderII(n, edges, t):
    graph = defaultdict(list)
    for u, v in connections:
        graph[u].append((v, 1))
        graph[v].append((u, 0))
    
    visited = [False] * n
    visited[t] = True
    
    queue = deque([t])
    changes = 0
    
    while queue:
        city = queue.popleft()
        
        for neigh_city, cost in graph[city]:
            if not visited[neigh_city]:
                visited[neigh_city] = True
                changes += cost
                queue.append(neigh_city)
    
    return changes
    
    
def minReorderIII(n, edges, t):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append((v, 1))
        graph[v].append((u, 0))
        
    visited = set()
    
    def dfs(city):
        visited.add(city)
        changes = 0
        for nei, cost in graph[city]:
            if nei not in visited:
                if cost == 0:
                    changes += 1 # edge direction is wrong
                changes += dfs(nei)
        return changes
    
    return dfs(t)

n = 6
connections = [[0,1],[1,3],[2,3],[4,0],[4,5]]
print(minReorderII(6, connections, 2))
