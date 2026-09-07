"""At Google, engineers are building a large internal system where different services (represented as nodes in a Directed Acyclic Graph, or DAG) depend on each other. In this context, a directed edge from node u to node v (u → v) means that service u must be completed before service v.

Task: For each node i, find the length of the longest path in the DAG that includes node i.

Rules:

You are given a Directed Acyclic Graph (DAG) with N nodes and M directed edges.
For each node i (1 ≤ i ≤ N), determine the length of the longest path in the DAG that passes through node i.
Constraints: 1 ≤ N, M ≤ 200,000"""

from collections import defaultdict, deque


def longestPathThroughEachNode(n, edges):
    graph = defaultdict(list)
    indegree = [0] * (n+1)
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1
    
    queue = deque([i for i in range(1, n+1) if indegree[i] == 0])
    topo_order = []
    while queue:
        node = queue.popleft()
        topo_order.append(node)
        for neigh in graph[node]:
            indegree[neigh] -= 1
            if indegree[neigh] == 0:
                queue.append(neigh)
    
    # pass 1: longest path ending at each node
    end_at = [1] * (n + 1)
    for u in topo_order:
        for v in graph[u]:
            end_at[v] = max(end_at[v], end_at[u] + 1)

    # pass 2: longest path starting at each node
    start_at = [1] * (n + 1)
    for u in reversed(topo_order):
        for v in graph[u]:
            start_at[u] = max(start_at[u], start_at[v] + 1)
    
    return [end_at[i] + start_at[i] - 1 for i in range(1, n + 1)]


edges = [(1,2),(1,3),(2,4),(3,4),(4,5)]
print(longestPathThroughEachNode(5, edges))  # [4, 4, 4, 4, 4]