"""There is a simple directed graph with n nodes labeled from 0 to n - 1. The graph would form a tree if its edges were bi-directional.

You are given an integer n and a 2D integer array edges, where edges[i] = [ui, vi] represents a directed edge going from node ui to node vi.

An edge reversal changes the direction of an edge, i.e., a directed edge going from node ui to node vi becomes a directed edge going from node vi to node ui.

For every node i in the range [0, n - 1], your task is to independently calculate the minimum number of edge reversals required so it is possible to reach any other node starting from node i through a sequence of directed edges.

Return an integer array answer, where answer[i] is the minimum number of edge reversals required so it is possible to reach any other node starting from node i through a sequence of directed edges."""
from collections import defaultdict


def minEdgeReversals(n, edges: list[list[int]]) -> list[int]:
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append((v, 0))
        graph[v].append((u, 1))
    
    visited = [False] * n
    answer = [0] * n
    
    # 1st DFS: Compute for node 0
    def dfs(u):
        visited[u] = True
        reversals = 0
        
        for v, cost in graph[u]:
            if not visited[v]:
                reversals += cost + dfs(v)
        
        return reversals
    
    answer[0] = dfs(0)
    
    # 2nd DFS: Rerooting
    def dfs_reroot(u):
        for v, w in graph[u]:
            if answer[v] == 0 and v != 0:
                if w == 0:
                    answer[v] = answer[u] + 1
                else:
                    answer[v] = answer[u] - 1
                dfs_reroot(v)

    dfs_reroot(0)
    
    return answer


n = 4
edges = [[2,0],[2,1],[1,3]]
print(minEdgeReversals(n, edges))
